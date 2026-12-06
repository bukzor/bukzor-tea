"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's four rules, by its numbers.
"""

from collections import deque
from collections.abc import Callable, Sequence
from typing import Never, final

from .host import Read
from .loop import UNSTARTED, Output, Unstarted, step
from .machine import Each, Machine
from .sampling import Sample, Waiting, arrivals, served


@final
class Pump[State, Message, View, Caused = Never]:
    """The program's state, a first-in-first-out queue of events, an
    interpreter of what the program causes and of `Read`, and a reconciler for
    each level-output.

    A pump wires no source of events itself: the subscriptions reconciler
    starts and stops the sources the program's subscriptions match, each
    `Sampled` as its source and the class it is taken at, and a source appends
    what it gives. The host calls `drain`.

    It serves `Sampled` itself: at an event a held `Sampled(source, at)` is
    taken at, it causes `Read(source)`, takes back the reading the host's
    module gives at once, and gives the program `Sample(reading, event)` there
    and then. So it gives the program what `Reference(program)` would, in the
    same order, wherever `Reference`'s statement of their relation says so.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        interpret: Callable[[Caused | Read], None],
        reconcile_subscriptions: Callable[[Sequence[Each[object]]], None],
        reconcile_view: Callable[[View], None],
    ):
        self.program = program
        self.interpret = interpret
        self.reconcile_subscriptions = reconcile_subscriptions
        self.reconcile_view = reconcile_view
        self.last_applied: Output[Message, Caused, View] | None = None
        self.state: State | Unstarted = UNSTARTED
        self.queue: deque[object | None] = deque([None])  # None: the start

    def append(self, event: object) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(event)

    def drain(self) -> None:
        """Step everything in the queue, in order, until it is empty."""
        while self.queue:
            # 2. One at a time.
            for arrival in self.to_give(self.queue.popleft()):
                self.state, output = step(self.program, self.state, arrival)

                # 4. Reconcile each level-output that changed, before what was
                # caused is performed: its result can be seen at a source just
                # begun.
                self.reconcile(output)

                # 3. Perform what the call caused, in order, each once.
                for caused in output.caused:
                    self.interpret(caused)

    def to_give(self, event: object | None) -> Sequence[object | None]:
        """What the program is to be given for `event`, each at its turn: the
        event, if it holds it, and its sample for each `Sampled` it holds taken
        at it, each read now.
        """
        if self.last_applied is None:
            assert event is None, event
            return (None,)
        else:
            return [
                Sample(self.read(a.source), a.at) if isinstance(a, Waiting) else a
                for a in arrivals(self.last_applied.subscriptions, event)
            ]

    def read(self, source: type[object]) -> object:
        """A reading of `source`, which the host's module gives at once when it
        is caused `Read(source)`.
        """
        queued = len(self.queue)
        self.interpret(Read(source))
        assert len(self.queue) == queued + 1, (source, self.queue)
        reading = self.queue.pop()
        assert isinstance(reading, source), (source, reading)
        return reading

    def reconcile(self, output: Output[Message, Caused, View]) -> None:
        last = self.last_applied
        subscriptions = served(output.subscriptions)
        if last is None or served(last.subscriptions) != subscriptions:
            self.reconcile_subscriptions(subscriptions)
        if last is None or last.view != output.view:
            self.reconcile_view(output.view)
        self.last_applied = output
