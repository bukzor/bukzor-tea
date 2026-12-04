"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's four rules.
"""

from collections import deque
from collections.abc import Callable, Sequence
from typing import Never

from .sources.sources import Subscription
from .tea import Arrival, Cmd, Loop, Machine, Output, Reply, Sample, step
from .wire import Data

type Answer = Callable[[Data], None]  # appends Reply(tag, outcome) to the queue


class Pump[State, Message, Level, View, Request = Never]:
    """One `Loop`, a first-in-first-out queue of arrivals and samples, an
    interpreter, and a reconciler for each level-output.

    Constructing a pump is how a program is registered with the runtime. It
    wires no source of messages itself: the subscriptions reconciler starts and
    stops the sources the program names. The callbacks only append; the host
    calls `drain`.
    """

    def __init__(
        self,
        program: Machine[State, Message, Level, View, Cmd[Request, Message]],
        sample_level: Callable[[], Level],
        interpret: Callable[[Request, Answer], None],
        reconcile_subscriptions: Callable[[Sequence[Subscription[Message]]], None],
        reconcile_view: Callable[[View], None],
    ):
        self.program = program
        self.sample_level = sample_level
        self.interpret = interpret
        self.reconcile_subscriptions = reconcile_subscriptions
        self.reconcile_view = reconcile_view
        self.in_place: Output[Request, Message, View] | None = None  # last applied
        self.loop: Loop[State, Message] | None = None  # the first step starts it
        self.queue: deque[Arrival[Message] | Sample] = deque([Sample()])

    def append(self, arrival: Arrival[Message]) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(arrival)

    def sample(self) -> None:
        """1. Ask for the level-outputs at a fresh level-input, as a frame does."""
        self.queue.append(Sample())

    def drain(self) -> None:
        """Step everything in the queue, in order, until it is empty."""
        while self.queue:
            # 2. One at a time, with the level-input sampled once.
            arrival = self.queue.popleft()
            self.loop, output = step(
                self.program, self.loop, arrival, self.sample_level()
            )

            # 3. Perform the call's commands, in order, each once.
            for sent in output.edge_out:
                self.interpret(sent.request, self.answer_for(sent.tag))

            # 4. Between calls, reconcile each level-output that changed.
            self.reconcile(output)

    def answer_for(self, tag: int) -> Answer:
        """An answer bound to `tag` now: a lambda in the loop would see the last."""
        return lambda outcome: self.append(Reply(tag, outcome))

    def reconcile(self, output: Output[Request, Message, View]) -> None:
        last = self.in_place
        if last is None or tuple(last.subscriptions) != tuple(output.subscriptions):
            self.reconcile_subscriptions(output.subscriptions)
        if last is None or last.view != output.view:
            self.reconcile_view(output.view)
        self.in_place = output
