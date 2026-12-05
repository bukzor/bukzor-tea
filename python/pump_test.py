from collections.abc import Sequence

import ask
import canvas
from tea.pump import Pump, Respond
from tea.sources.browser import Key, KeyDowns
from tea.sources.sources import Inbox, Instant, Now, Subscription, Watch
from tea.wire import Data, decode


class Sources[Message]:
    """The host's sources of messages, which run only while subscribed to: what
    a page's keyboard listener, or an outside inbox, would be.
    """

    def __init__(self):
        self.running: Sequence[Subscription[Message]] = ()
        self.reconciled: list[Sequence[Subscription[Message]]] = []

    def reconcile(self, subscriptions: Sequence[Subscription[Message]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def press(self, key: Key) -> list[Message]:
        return [s.message(key) for s in self.running if isinstance(s, KeyDowns)]

    def deliver(self, value: Data) -> list[Message]:
        return [decode(s.message, value) for s in self.running if isinstance(s, Inbox)]


class DescribePump:
    def it_runs_the_canvas_with_a_clock_and_two_reconcilers(self):
        clock = 5000
        sources = Sources[canvas.KeyDown]()
        drawn: list[canvas.View] = []

        # Named in full: pyright leaves Command unsolved for a program whose
        # edge-outputs are Never, ignoring its default (trash/never_output_repro).
        pump = Pump[canvas.State, canvas.KeyDown, canvas.World, canvas.View](
            canvas.CANVAS,
            sample_level=lambda: canvas.World(Instant(clock)),
            interpret=lambda command, respond: None,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=drawn.append,
        )
        pump.drain()
        for msg in sources.press(Key("r")):
            pump.append(msg)
        pump.drain()
        clock = 5016
        pump.refresh()  # a frame
        pump.drain()
        clock = 5040
        for msg in sources.press(Key(" ")):
            pump.append(msg)
        pump.drain()
        clock = 9000
        pump.refresh()
        pump.drain()

        keys = KeyDowns(canvas.KeyDown)
        assert sources.reconciled == [(keys,), (keys, Watch(Now)), (keys,)]
        assert [view.shader.time for view in drawn] == [0, 16, 40]

    def it_runs_the_asker_with_an_interpreter_that_responds_at_once(self):
        sources = Sources[ask.Message]()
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
        for msg in [*sources.deliver(5), *sources.deliver(7)]:
            pump.append(msg)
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
