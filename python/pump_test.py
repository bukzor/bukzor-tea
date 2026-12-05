from collections.abc import Sequence

import ask
import canvas
from tea.loop import Arrival
from tea.pump import Pump, Respond
from tea.sources.browser import KeyDowns
from tea.sources.sources import Event, Instant, Now, Subscription, Watch
from tea.wire import Data


class Sources:
    """The host's sources of events, which run only while subscribed to: what a
    page's keyboard listener, or whoever asks the asker, would be.
    """

    def __init__(self):
        self.running: Sequence[Subscription[object]] = ()
        self.reconciled: list[Sequence[Subscription[object]]] = []

    def reconcile(self, subscriptions: Sequence[Subscription[object]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def give(self, subscription: Subscription[object], value: Data) -> list[Arrival]:
        """The source `subscription` names gives `value`: an event, if it runs."""
        return [Event(subscription, value)] if subscription in self.running else []


class DescribePump:
    def it_runs_the_canvas_with_a_clock_and_two_reconcilers(self):
        clock = 5000
        sources = Sources()
        drawn: list[canvas.View] = []

        # Named in full: pyright leaves Command unsolved for a program whose
        # edge-outputs are Never, ignoring its default (trash/never_output_repro).
        pump = Pump[canvas.State, canvas.Message, canvas.World, canvas.View](
            canvas.CANVAS,
            sample_level=lambda: canvas.World(Instant(clock)),
            interpret=lambda command, respond: None,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=drawn.append,
        )
        pump.drain()
        for event in sources.give(KeyDowns(), "r"):
            pump.append(event)
        pump.drain()
        clock = 5016
        pump.refresh()  # a frame
        pump.drain()
        clock = 5040
        for event in sources.give(KeyDowns(), " "):
            pump.append(event)
        pump.drain()
        clock = 9000
        pump.refresh()
        pump.drain()

        keys = KeyDowns()
        assert sources.reconciled == [(keys,), (keys, Watch(Now())), (keys,)]
        assert [view.shader.time for view in drawn] == [0, 16, 40]

    def it_runs_the_asker_with_an_interpreter_that_responds_at_once(self):
        sources = Sources()
        events: list[object] = []

        def interpret(command: ask.Command, respond: Respond):
            events.append(command)
            match command:
                case ask.Double(n):
                    respond(2 * n)
                case ask.Hello() | ask.Log():
                    respond(None)

        pump = Pump(
            ask.ASKER,
            sample_level=lambda: None,
            interpret=interpret,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=events.append,
        )
        pump.drain()
        for event in [*sources.give(ask.Asks(), 5), *sources.give(ask.Asks(), 7)]:
            pump.append(event)
        pump.drain()

        # A response made during a call is a later arrival, behind the second ask.
        assert events == [
            ask.Hello(),
            ask.View(0),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
            ask.View(10),
            ask.View(24),
        ]
