"""The pump: the impure caller of a run, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's rules, by their numbers.
"""

from collections import deque
from collections.abc import Callable, Sequence
from typing import Never, final

from .core import (
    Changes,
    Event,
    Hold,
    Machine,
    Output,
    Run,
    Show,
    Subscription,
    is_value,
)


class Failed(Exception):
    """The pump has failed, and takes nothing more: a drain raised this
    exception's cause.
    """


@final
class Pump[State, Message, View, Caused = Never]:
    """A program's run, as a tea machine (`Running`, or a monitor of it), and the
    state it has reached; a first-in-first-out queue of events; the outputs the
    run gave whose changes and causes are not yet performed; `Changes`, which
    gives those changes; and three functions of its host's: what refuses a
    subscription the host cannot serve, what performs what the program causes,
    and what performs `Hold` and `Show`.

    A pump wires no source of events itself: a `Hold` starts and stops the
    sources the program's subscriptions name, and its host appends what they
    give, then calls `drain`.

    Made, it begins the run, and holds the output of its first state, what the
    run holds and shows there, not yet performed. Its first drain causes `Hold`
    and `Show` of that state before it takes any event: so its host knows what
    the program holds before the program is given anything.
    """

    def __init__(
        self,
        running: Machine[
            Run[State, Message, View, Caused],
            object,
            View,
            Output[Message, View, Caused],
        ],
        perform: Callable[[Caused], None],
        change: Callable[[Hold | Show[View]], None],
        refuse_unserved: Callable[[Sequence[Subscription[object]]], None],
    ):
        self.perform = perform
        self.change = change
        self.refuse_unserved = refuse_unserved
        self.queue: deque[Event] = deque()
        self.draining = False
        self.failure: BaseException | None = None
        self.running = running
        self.run = running.init()
        first = Output[object, View, Caused](
            (), running.subscriptions(self.run), running.view(self.run)
        )
        self.unperformed: deque[Output[object, View, Caused]] = deque((first,))
        self.changes = Changes[View]()

    def append(self, *events: Event) -> None:
        """1. Whatever happens is appended to the queue, each event a value
        (`is_value`): all of `events`, in order, or none. This never steps the
        run.

        The checker refuses an event whose class is not hashable, as a dataclass
        not frozen; it passes one that holds what is not, as a frozen dataclass
        holding a list. The assertion is for that: what an event holds.
        """
        for event in events:
            assert is_value(event), (
                f"{event!r} is no value: an event is counted once by `==` and "
                "hashing, and recorded, so it holds only values, as a frozen "
                "dataclass of frozen dataclasses does"
            )
        self.queue.extend(events)

    def drain(self) -> None:
        """Perform each output not yet performed, then take everything in the
        queue, in order, until it is empty. Asked while it drains, it does
        nothing more: the drain under way takes what was appended.

        A drain that raises fails the pump, and does nothing else: the error is
        raised, and every later drain raises `Failed` from it, taking nothing.
        The run stays where its last step that returned left it, at a whole
        event.
        """
        self.refuse_if_failed()
        if self.draining:
            return
        self.draining = True
        try:
            self.perform_unperformed()
            while self.queue:
                self.take(self.queue.popleft())
        except BaseException as error:
            self.failure = error
            raise
        self.draining = False

    def refuse_if_failed(self) -> None:
        """Once a drain has raised, raise `Failed` from what it raised: a failed
        pump takes nothing more, and says so.
        """
        if self.failure is not None:
            raise Failed() from self.failure

    def take(self, event: Event) -> None:
        """Step the run at `event` (rules 2 and 5, in `tea/core/run.py`), and perform
        the output of each call it made.
        """
        self.run, outputs = self.running.update(self.run, event)
        self.unperformed.extend(outputs)
        self.perform_unperformed()

    def perform_unperformed(self) -> None:
        """Perform each output not yet performed, in order."""
        while self.unperformed:
            output = self.unperformed.popleft()

            # 3. Refuse what the host cannot serve, as it is held. Then cause
            # `Hold` or `Show` of what changed: before what the call caused is
            # performed, so that a cause acts on the world the call's output
            # describes.
            self.refuse_unserved(output.subscriptions)
            self.changes, changed = self.changes.step(output)
            for change in changed:
                self.change(change)

            # 4. Perform what the call caused, in order, each once.
            for caused in output.caused:
                self.perform(caused)
