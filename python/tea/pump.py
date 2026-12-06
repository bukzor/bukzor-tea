"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's four rules, by its numbers.
"""

from collections import deque
from collections.abc import Callable, Sequence
from typing import Never, final

from .loop import UNSTARTED, Output, Unstarted, step
from .machine import Each, Program


@final
class Pump[State, Message, View, Caused = Never]:
    """The program's state, a first-in-first-out queue of events, an
    interpreter of what the program causes, and a reconciler for each
    level-output.

    A pump wires no source of events itself: the subscriptions reconciler
    starts and stops the sources the program's subscriptions match, and a
    source appends what it gives. The host calls `drain`.
    """

    def __init__(
        self,
        program: Program[State, Message, View, Caused],
        interpret: Callable[[Caused], None],
        reconcile_subscriptions: Callable[[Sequence[Each[Message]]], None],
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
            event = self.queue.popleft()
            self.state, output = step(self.program, self.state, event)

            # 4. Reconcile each level-output that changed, before what was
            # caused is performed: its result can be seen at a source just begun.
            self.reconcile(output)

            # 3. Perform what the call caused, in order, each once.
            for caused in output.caused:
                self.interpret(caused)

    def reconcile(self, output: Output[Message, Caused, View]) -> None:
        last = self.last_applied
        if last is None or tuple(last.subscriptions) != tuple(output.subscriptions):
            self.reconcile_subscriptions(output.subscriptions)
        if last is None or last.view != output.view:
            self.reconcile_view(output.view)
        self.last_applied = output
