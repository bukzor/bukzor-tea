"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's four rules.
"""

from collections import deque
from collections.abc import Callable, Sequence
from typing import Never, final

from . import host
from .loop import UNSTARTED, Output, Unstarted, step
from .machine import Machine


@final
class Pump[State, Message, View, Command: host.Command = Never]:
    """The program's state, a first-in-first-out queue of events, an
    interpreter, and a reconciler for each level-output.

    A pump wires no source of events itself: the subscriptions reconciler
    starts and stops the sources the program names, and a source appends what it
    gives. The host calls `drain`.
    """

    def __init__(
        self,
        program: Machine[State, Message, View, Command],
        interpret: Callable[[Command], None],
        reconcile_subscriptions: Callable[[Sequence[host.Subscription[object]]], None],
        reconcile_view: Callable[[View], None],
    ):
        self.program = program
        self.interpret = interpret
        self.reconcile_subscriptions = reconcile_subscriptions
        self.reconcile_view = reconcile_view
        self.last_applied: Output[Command, View] | None = None
        self.state: State | Unstarted = UNSTARTED
        self.queue: deque[host.Event | None] = deque([None])  # None: the start

    def append(self, event: host.Event) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(event)

    def drain(self) -> None:
        """Step everything in the queue, in order, until it is empty."""
        while self.queue:
            # 2. One at a time.
            event = self.queue.popleft()
            self.state, output = step(self.program, self.state, event)

            # 3. Reconcile each level-output that changed, before the commands:
            # what a command causes can be seen at a source it has just begun.
            self.reconcile(output)

            # 4. Perform the call's commands, in order, each once.
            for command in output.commands:
                self.interpret(command)

    def reconcile(self, output: Output[Command, View]) -> None:
        last = self.last_applied
        if last is None or tuple(last.subscriptions) != tuple(output.subscriptions):
            self.reconcile_subscriptions(output.subscriptions)
        if last is None or last.view != output.view:
            self.reconcile_view(output.view)
        self.last_applied = output
