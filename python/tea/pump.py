"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's rules, by their numbers.
"""

from collections import deque
from collections.abc import Callable, Mapping, Sequence
from typing import Never, final

from .loop import Output, step
from .machine import Machine, Mealy, Source, Subscription, sources_of


@final
class Pump[State, Message, View, Caused = Never]:
    """The program's state, and the mealy machine of each subscription it
    holds; a first-in-first-out queue of events; a performer of what the
    program causes; and a reconciler for each level-output.

    A pump wires no source of events itself: the sources reconciler starts and
    stops the sources the program's subscriptions name, and a source appends
    what it gives. The host calls `drain`.

    Made, it holds the program's first state, and has reconciled each of its
    level-outputs: so its host knows what the program holds before it gives
    any event.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        perform: Callable[[Caused], None],
        reconcile_sources: Callable[[Sequence[Source]], None],
        reconcile_view: Callable[[View], None],
    ):
        self.program = program
        self.perform = perform
        self.reconcile_sources = reconcile_sources
        self.reconcile_view = reconcile_view
        self.queue: deque[object] = deque()
        self.state = program.init()
        self.last_applied = Output[Message, View, Caused](
            (), program.subscriptions(self.state), program.view(self.state)
        )
        self.machines: Mapping[Subscription[Message], Mealy[Message]] = {
            s: s for s in self.last_applied.subscriptions
        }
        reconcile_sources(sources_of(self.last_applied.subscriptions))
        reconcile_view(self.last_applied.view)

    def append(self, event: object) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(event)

    def drain(self) -> None:
        """Take everything in the queue, in order, until it is empty."""
        while self.queue:
            self.take(self.queue.popleft())

    def take(self, event: object) -> None:
        """2. Step the machine of each subscription the program holds at `event`,
        and give the program what they give, each once, in order.
        """
        stepped = {s: m.step(event) for s, m in self.machines.items()}
        given = (m for _, messages in stepped.values() for m in messages)
        for message in dict.fromkeys(given):
            self.state, output = step(self.program, self.state, message)

            # 3. Reconcile each level-output that changed, before what was
            # caused is performed: so a source it took up runs by then.
            self.reconcile(output)

            # 4. Perform what the call caused, in order, each once.
            for caused in output.caused:
                self.perform(caused)

        # 5. Keep the machine of each subscription still held; start the
        # machine of each newly held at its first state.
        had = {s: machine for s, (machine, _) in stepped.items()}
        self.machines = {s: had.get(s, s) for s in self.last_applied.subscriptions}

    def reconcile(self, output: Output[Message, View, Caused]) -> None:
        last = self.last_applied
        sources = sources_of(output.subscriptions)
        if sources_of(last.subscriptions) != sources:
            self.reconcile_sources(sources)
        if last.view != output.view:
            self.reconcile_view(output.view)
        self.last_applied = output
