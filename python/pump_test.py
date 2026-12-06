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
        sources = Sources()
        drawn: list[canvas.View] = []

        pump = tea.Pump(
            canvas.CANVAS,
            interpret=lambda command, respond: None,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=drawn.append,
        )

        def give(subscription: tea.Subscription[object], value: tea.Data) -> None:
            for event in sources.give(subscription, value):
                pump.append(event)
            pump.drain()

        keys, frames = browser.KeyDowns(), browser.Frames()
        pump.drain()
        give(keys, "r")  # run
        give(frames, 5016)
        give(frames, 5032)
        give(keys, " ")  # pause
        give(frames, 5056)  # wait: the source is not running, so no event
        give(frames, 8992)
        give(keys, ".")  # step, paused
        give(keys, "r")  # resume
        give(frames, 9026)  # the first frame since: the time is not counted
        give(frames, 9042)

        assert sources.reconciled == [(keys,), (keys, frames), (keys,), (keys, frames)]
        assert [view.shader.time for view in drawn] == [0, 16, 32, 48]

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
