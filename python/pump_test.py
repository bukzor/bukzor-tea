from collections.abc import Sequence

import ask
import canvas
from tea.pump import Answer, Pump
from tea.sources.browser import Frames, Key, KeyDowns
from tea.sources.sources import Inbox, Subscription
from tea.tea import Dispatch
from tea.wire import Data, decode


class Sources[Message]:
    """The host's sources of messages, which run only while subscribed to: what
    a page's keyboard listener, or an outside inbox, would be.
    """

    def __init__(self):
        self.running: Sequence[Subscription[Message]] = ()
        self.reconciled: list[Sequence[Subscription[Message]]] = []
        self.sent: list[Dispatch[Message]] = []

    def reconcile(self, subscriptions: Sequence[Subscription[Message]]) -> None:
        self.running = subscriptions
        self.reconciled.append(subscriptions)

    def press(self, key: Key) -> list[Dispatch[Message]]:
        return [Dispatch(s.send(key)) for s in self.running if isinstance(s, KeyDowns)]

    def deliver(self, value: Data) -> list[Dispatch[Message]]:
        return [
            Dispatch(decode(s.send, value))
            for s in self.running
            if isinstance(s, Inbox)
        ]


class DescribePump:
    def it_runs_the_canvas_with_a_clock_and_two_reconcilers(self):
        clock = 5000
        sources = Sources[canvas.KeyDown]()
        drawn: list[canvas.View] = []

        # Named in full: pyright leaves Request unsolved for a program whose
        # edge-outputs are Never, ignoring its default (trash/never_output_repro).
        pump = Pump[canvas.State, canvas.KeyDown, canvas.World, canvas.View](
            canvas.CANVAS,
            sample_level=lambda: canvas.World(canvas.Instant(clock)),
            interpret=lambda request, answer: None,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=drawn.append,
        )
        pump.drain()
        for dispatch in sources.press(Key("r")):
            pump.append(dispatch)
        pump.drain()
        clock = 5016
        pump.sample()  # a frame
        pump.drain()
        clock = 5040
        for dispatch in sources.press(Key(" ")):
            pump.append(dispatch)
        pump.drain()
        clock = 9000
        pump.sample()
        pump.drain()

        keys = KeyDowns(canvas.KeyDown)
        assert sources.reconciled == [(keys,), (keys, Frames()), (keys,)]
        assert [view.shader.time for view in drawn] == [0, 16, 40]

    def it_runs_the_asker_with_an_interpreter_that_answers_at_once(self):
        sources = Sources[ask.Message]()
        events: list[object] = []

        def double(request: ask.Request, answer: Answer):
            events.append(request)
            match request:
                case ask.Double(n):
                    answer(2 * n)
                case ask.Hello() | ask.Log():
                    pass

        pump = Pump(
            ask.ASKER,
            sample_level=lambda: None,
            interpret=double,
            reconcile_subscriptions=sources.reconcile,
            reconcile_view=events.append,
        )
        pump.drain()
        for dispatch in [*sources.deliver(5), *sources.deliver(7)]:
            pump.append(dispatch)
        pump.drain()

        # An answer made during a call is a later arrival, behind the second ask.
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
