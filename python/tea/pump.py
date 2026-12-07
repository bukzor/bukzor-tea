"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's rules, by their numbers. And what
the pump causes: `Hold` and `Show`.
"""

from collections import deque
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from typing import Never, final

from .loop import Output, step
from .machine import Machine, Mealy, Source, Subscription, sources_of


@dataclass(frozen=True)
class Hold:
    """That `sources` run, and no others: those the subscriptions the program
    holds name.
    """

    sources: Sequence[Source]


@dataclass(frozen=True)
class Show[View]:
    """That `view` be shown."""

    view: View


class Failed(Exception):
    """The pump has failed, and takes nothing more: a drain raised this
    exception's cause.
    """


@final
class Pump[State, Message, View, Caused = Never]:
    """The program's state, and the mealy machine of each subscription it
    holds; a first-in-first-out queue of events; and a performer, of what the
    program causes and of what the pump causes: `Hold` and `Show`, each when
    what it names changes.

    A pump wires no source of events itself: a `Hold` starts and stops the
    sources the program's subscriptions name, and its host appends what they
    give, then calls `drain`.

    Made, it holds the program's first state, and has caused nothing. Its
    first drain causes `Hold` and `Show` of that state before it takes any
    event: so its host knows what the program holds before the program is
    given anything.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Caused],
        perform: Callable[[Caused | Hold | Show[View]], None],
    ):
        self.program = program
        self.perform = perform
        self.queue: deque[object] = deque()
        self.draining = False
        self.failure: BaseException | None = None
        self.state = program.init()
        self.latest = Output[Message, View, Caused](
            (), program.subscriptions(self.state), program.view(self.state)
        )
        self.applied: Output[Message, View, Caused] | None = None
        self.machines: Mapping[Subscription[Message], Mealy[Message]] = {
            s: s for s in self.latest.subscriptions
        }

    def append(self, event: object) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(event)

    def drain(self) -> None:
        """Bring the world to the program's levels (rule 3), then take everything
        in the queue, in order, until it is empty. Asked while it drains, it does
        nothing more: the drain under way takes what was appended.

        A drain that raises fails the pump, and does nothing else: the error is
        raised, and every later drain raises `Failed` from it, taking nothing.
        The program's state stays what the last `step` that returned gave.
        """
        if self.failure is not None:
            raise Failed() from self.failure
        if self.draining:
            return
        self.draining = True
        try:
            self.apply()
            while self.queue:
                self.take(self.queue.popleft())
        except BaseException as error:
            self.failure = error
            raise
        self.draining = False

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
            if givers.isdisjoint(self.latest.subscriptions):
                continue  # dropped: each subscription that gave it was dropped
            self.state, self.latest = step(self.program, self.state, message)

            # 3. Cause `Hold` of the sources named, or `Show` of the view, if
            # changed: before what the call caused is performed, so that a cause
            # acts on the world the program's state describes.
            self.apply()

            # 4. Perform what the call caused, in order, each once.
            for caused in self.latest.caused:
                self.perform(caused)

        # 5. Keep the machine of each subscription still held; start the
        # machine of each newly held at its first state.
        next_machine = {s: machine for s, (machine, _) in stepped.items()}
        self.machines = {s: next_machine.get(s, s) for s in self.latest.subscriptions}

    def apply(self) -> None:
        """Bring the world to the latest call's levels: cause `Hold` of the
        sources its subscriptions name, if they differ, as a set, from those of
        the levels last applied, and `Show` of its view, if it differs; both,
        if none were.
        """
        applied, latest = self.applied, self.latest
        sources = sources_of(latest.subscriptions)
        if applied is None or set(sources_of(applied.subscriptions)) != set(sources):
            self.perform(Hold(sources))
        if applied is None or applied.view != latest.view:
            self.perform(Show(latest.view))
        self.applied = latest
