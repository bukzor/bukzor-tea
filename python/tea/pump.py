"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's rules, by their numbers. And what
the pump causes: `Hold` and `Show`.
"""

from collections import deque
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from typing import Never, final

from .loop import Output, step
from .machine import Machine, Mealy, Subscription

type Give = Callable[[object], None]
"""A module gives an event: the pump is given it, behind what is queued."""


@dataclass(frozen=True)
class Hold:
    """That the program be given what `subscriptions` give: that the sources
    they name run, as they configure them, and no others.
    """

    subscriptions: Sequence[Subscription[object]]


@dataclass(frozen=True)
class Show[View]:
    """That `view` be shown."""

    view: View


@final
class Pump[State, Message, View, Caused = Never]:
    """The program's state, and the mealy machine of each subscription it
    holds; a first-in-first-out queue of events; and a performer, of what the
    program causes and of what the pump causes: `Hold` and `Show`, each when
    the level-output it names changes.

    A pump wires no source of events itself: a `Hold` starts and stops the
    sources the program's subscriptions name, and a source appends what it
    gives. The host calls `drain`.

    Made, it holds the program's first state, and has caused `Hold` and `Show`
    of it: so its host knows what the program holds before it gives any event.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        perform: Callable[[Caused | Hold | Show[View], Give], None],
    ):
        self.program = program
        self.perform = perform
        self.queue: deque[object] = deque()
        self.state = program.init()
        self.last_applied = Output[Message, View, Caused](
            (), program.subscriptions(self.state), program.view(self.state)
        )
        self.machines: Mapping[Subscription[Message], Mealy[Message]] = {
            s: s for s in self.last_applied.subscriptions
        }
        perform(Hold(tuple(dict.fromkeys(self.machines))), self.append)
        perform(Show(self.last_applied.view), self.append)

    def append(self, event: object) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(event)

    def drain(self) -> None:
        """Take everything in the queue, in order, until it is empty."""
        while self.queue:
            self.take(self.queue.popleft())

    def take(self, event: object) -> None:
        """2. Step the machine of each subscription the program holds at `event`.
        Give the program what they give, each once, in order: each only while a
        subscription that gave it is still held.
        """
        stepped = {s: m.step(event) for s, m in self.machines.items()}
        given_by: dict[Message, set[Subscription[Message]]] = {}
        for subscription, (_, messages) in stepped.items():
            for message in messages:
                given_by.setdefault(message, set()).add(subscription)
        for message, givers in given_by.items():
            if givers.isdisjoint(self.last_applied.subscriptions):
                continue  # dropped: each subscription that gave it was dropped
            self.state, output = step(self.program, self.state, message)

            # 3. Cause `Hold` or `Show` of each level-output that changed, before
            # what the call caused: so a source it took up runs by then.
            self.apply(output)

            # 4. Perform what the call caused, in order, each once.
            for caused in output.caused:
                self.perform(caused, self.append)

        # 5. Keep the machine of each subscription still held; start the
        # machine of each newly held at its first state.
        next_machine = {s: machine for s, (machine, _) in stepped.items()}
        self.machines = {
            s: next_machine.get(s, s) for s in self.last_applied.subscriptions
        }

    def apply(self, output: Output[Message, View, Caused]) -> None:
        last = self.last_applied
        if set(last.subscriptions) != set(output.subscriptions):
            self.perform(Hold(tuple(dict.fromkeys(output.subscriptions))), self.append)
        if last.view != output.view:
            self.perform(Show(output.view), self.append)
        self.last_applied = output
