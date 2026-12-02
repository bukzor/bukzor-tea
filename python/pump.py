"""The pump: the impure caller of `step`, as `spec/README.md`, "The pump", states
it. Its numbered comments are that section's four rules.
"""

from collections import deque
from collections.abc import Callable

from tea import Arrival, Data, Program, Reply, equal, start, step

type Answer = Callable[[Data], None]  # appends Reply(tag, outcome) to the queue
type Interpreter = Callable[[Data, Answer], None]  # performs one request
type Reconciler = Callable[[Data], None]  # puts a level-output's new value in place


class Pump[State]:
    """One `Loop`, a first-in-first-out queue of arrivals, an interpreter, and a
    reconciler for each level-output.

    The callbacks only append; the host calls `drain`. An interpreter receives
    every request and tells the kinds apart itself.
    """

    def __init__(
        self,
        program: Program[State],
        sample_level: Callable[[], Data],
        interpret: Interpreter,
        reconcile_subscriptions: Reconciler,
        reconcile_view: Reconciler,
    ):
        self.program = program
        self.sample_level = sample_level
        self.interpret = interpret
        self.reconcilers = {
            "subscriptions": reconcile_subscriptions,
            "view": reconcile_view,
        }
        self.in_place: dict[str, Data] = {}  # what each reconciler last applied
        self.loop = start(program)
        self.queue: deque[Arrival] = deque([None])  # sends init's commands

    def append(self, arrival: Arrival) -> None:
        """1. Whatever happens is appended to the queue. This never calls `step`."""
        self.queue.append(arrival)

    def drain(self) -> None:
        """Step every arrival in the queue, in order, until it is empty."""
        while self.queue:
            # 2. One arrival at a time, with the level-input sampled once.
            arrival = self.queue.popleft()
            self.loop, output = step(
                self.program, self.loop, arrival, self.sample_level()
            )

            # 3. Perform the call's commands, in order, each once.
            for sent in output.edge_out:
                self.interpret(sent.request, self.answer_for(sent.tag))

            # 4. Between calls, reconcile each level-output that changed.
            self.reconcile("subscriptions", output.subscriptions)
            self.reconcile("view", output.view)

    def answer_for(self, tag: int) -> Answer:
        """An answer bound to `tag` now: a lambda in the loop would see the last."""
        return lambda outcome: self.append(Reply(tag, outcome))

    def reconcile(self, name: str, latest: Data) -> None:
        if name not in self.in_place or not equal(self.in_place[name], latest):
            self.reconcilers[name](latest)
            self.in_place[name] = latest
