from collections.abc import Sequence

import ask
import canvas
from tea import browser, tea


class Sources:
    """The host's sources of events, which run only while subscribed to: what a
    page's keyboard listener, or whoever asks the asker, would be.
    """

    def __init__(self):
        self.running: Sequence[tea.Subscription[object]] = ()
        self.reconciled: list[Sequence[tea.Subscription[object]]] = []

    def reconcile(self, subscriptions: Sequence[tea.Subscription[object]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def give(
        self, subscription: tea.Subscription[object], value: tea.Data
    ) -> list[tea.Arrival]:
        """The source `subscription` names gives `value`: an event, if it runs."""
        return [tea.Event(subscription, value)] if subscription in self.running else []


class DescribePump:
    def it_reconciles_only_what_changed(self):
        clock = 5000
        sources = Sources()
        drawn: list[canvas.View] = []

        # Named in full: pyright leaves Command unsolved for a program whose
        # edge-outputs are Never, ignoring its default.
        pump = tea.Pump[canvas.State, canvas.Message, canvas.World, canvas.View](
            canvas.CANVAS,
            sample_level=lambda: canvas.World(tea.Instant(clock)),
            interpret=lambda command, respond: None,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=drawn.append,
        )
        pump.drain()
        for event in sources.give(browser.KeyDowns(), "r"):
            pump.append(event)
        pump.drain()
        clock = 5016
        pump.refresh()  # a frame
        pump.drain()
        clock = 5040
        for event in sources.give(browser.KeyDowns(), " "):
            pump.append(event)
        pump.drain()
        clock = 9000
        pump.refresh()
        pump.drain()

        keys = browser.KeyDowns()
        assert sources.reconciled == [(keys,), (keys, tea.Watch(tea.Now())), (keys,)]
        assert [view.shader.time for view in drawn] == [0, 16, 40]

    def it_queues_a_response_behind_earlier_arrivals(self):
        sources = Sources()
        seen: list[object] = []

        def interpret(command: ask.Command, respond: tea.Respond):
            seen.append(command)
            match command:
                case ask.Double(n):
                    respond(2 * n)
                case ask.Hello() | ask.Log():
                    respond(None)

        pump = tea.Pump(
            ask.ASKER,
            sample_level=lambda: None,
            interpret=interpret,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=seen.append,
        )
        pump.drain()
        for event in [*sources.give(ask.Asks(), 5), *sources.give(ask.Asks(), 7)]:
            pump.append(event)
        pump.drain()

        # A response made during a call is a later arrival, behind the second ask.
        assert seen == [
            ask.Hello(),
            ask.View(0),
            ask.Double(5),
            ask.Log(5),
            ask.Double(7),
            ask.Log(7),
            ask.View(10),
            ask.View(24),
        ]
