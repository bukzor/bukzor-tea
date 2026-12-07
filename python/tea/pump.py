"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's four rules, by its numbers.
"""

from collections import deque
from collections.abc import Callable, Sequence
from typing import Never, final

from .host import Read
from .loop import Output, step
from .machine import Each, Machine, Source, Subscription, sources_of
from .sampling import Sample, Sampled


@final
class Pump[State, Message, View, Caused = Never]:
    """The program's state, a first-in-first-out queue of events, an
    interpreter of what the program causes and of `Read`, and a reconciler for
    each level-output.

    A pump wires no source of events itself: the sources reconciler starts and
    stops the sources the program's subscriptions name, and a source appends
    what it gives. The host calls `drain`.

    Made, it holds the program's first state, and has reconciled each of its
    level-outputs: so its host knows what the program holds before it gives
    any event.

    It serves `Each` and `Sampled` itself, and no other subscription. At an
    event a held `Sampled(source, at)` is taken at, it causes `Read(source)`,
    takes back the reading the host's module gives at once, and gives the
    program `Sample(reading, event)` there and then. So it gives the program
    what `Reference(program)` would, in the same order, wherever `Reference`'s
    statement of their relation says so.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        interpret: Callable[[Caused | Read], None],
        reconcile_sources: Callable[[Sequence[Source]], None],
        reconcile_view: Callable[[View], None],
    ):
        self.program = program
        self.interpret = interpret
        self.reconcile_sources = reconcile_sources
        self.reconcile_view = reconcile_view
        self.queue: deque[object] = deque()
        self.state = program.init()
        self.last_applied = Output[Message, View, Caused](
            (), program.subscriptions(self.state), program.view(self.state)
        )
        reconcile_sources(sources_of(self.last_applied.subscriptions))
        reconcile_view(self.last_applied.view)

    def append(self, event: object) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(event)

    def drain(self) -> None:
        """Step everything in the queue, in order, until it is empty."""
        while self.queue:
            # 2. One at a time.
            for arrival in self.to_give(self.queue.popleft()):
                self.state, output = step(self.program, self.state, arrival)

                # 3. Reconcile each level-output that changed, before what was
                # caused is performed: its result can be seen at a source just
                # begun.
                self.reconcile(output)

                # 4. Perform what the call caused, in order, each once.
                for caused in output.caused:
                    self.interpret(caused)

    def to_give(self, event: object) -> Sequence[object]:
        """What the program is to be given for `event`, each at its turn: what
        each subscription it holds gives at it, each once, in order.
        """
        held = self.last_applied.subscriptions
        return tuple(dict.fromkeys(m for s in held for m in self.serve(s, event)))

    def serve(
        self, subscription: Subscription[object], event: object
    ) -> Sequence[object]:
        """What `subscription` gives at `event`: an `Each` the event, if of its
        source; a `Sampled` the sample of its source read now, if taken at it.
        A `Sampled` is not taken at a reading of its own source.
        """
        match subscription:
            case Each(source):
                return (event,) if isinstance(event, source) else ()
            case Sampled(source, at):
                taken = isinstance(event, at) and not isinstance(event, source)
                return (Sample(self.read(source), event),) if taken else ()
            case _:
                raise AssertionError(subscription)

    def read(self, source: Source) -> object:
        """A reading of `source`, which the host's module gives at once when it
        is caused `Read(source)`.
        """
        queued = len(self.queue)
        self.interpret(Read(source))
        assert len(self.queue) == queued + 1, (source, self.queue)
        reading = self.queue.pop()
        assert isinstance(reading, source), (source, reading)
        return reading

    def reconcile(self, output: Output[Message, View, Caused]) -> None:
        last = self.last_applied
        sources = sources_of(output.subscriptions)
        if sources_of(last.subscriptions) != sources:
            self.reconcile_sources(sources)
        if last.view != output.view:
            self.reconcile_view(output.view)
        self.last_applied = output
