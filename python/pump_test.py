import ask
import canvas
from pump import Answer, Pump
from tea import Data, Dispatch, Msg


def key(key: str) -> Dispatch:
    return Dispatch(canvas.keydown(key))


class DescribePump:
    def it_runs_the_canvas_with_a_clock_and_two_reconcilers(self):
        clock = 5000
        frames: list[Data] = []
        drawn: list[Data] = []

        def no_commands(request: Data, answer: Answer):
            raise AssertionError(request)

        pump = Pump(
            canvas.PROGRAM,
            sample_level=lambda: {"now": clock},
            interpret=no_commands,
            reconcile_subscriptions=frames.append,
            reconcile_view=drawn.append,
        )
        pump.drain()
        pump.append(key("r"))
        pump.drain()
        clock = 5016
        pump.append(None)  # a frame
        pump.drain()
        clock = 5040
        pump.append(key(" "))
        pump.drain()
        clock = 9000
        pump.append(None)
        pump.drain()

        assert frames == [["keydown"], ["keydown", "frames"], ["keydown"]]
        assert drawn == [
            {"shader": {"time": 0}, "help": None},
            {"shader": {"time": 16}, "help": None},
            {"shader": {"time": 40}, "help": None},
        ]

    def it_runs_the_asker_with_an_interpreter_that_answers_at_once(self):
        events: list[tuple[str, Data]] = []

        def double(request: Data, answer: Answer):
            events.append(("perform", request))
            match request:
                case {"double": int(n)}:
                    answer(2 * n)
                case _:
                    pass

        pump = Pump(
            ask.PROGRAM,
            sample_level=lambda: None,
            interpret=double,
            reconcile_subscriptions=lambda subscriptions: None,
            reconcile_view=lambda view: events.append(("view", view)),
        )
        pump.append(Dispatch(Msg("/ask", 5)))
        pump.append(Dispatch(Msg("/ask", 7)))
        pump.drain()

        # An answer made during a call is a later arrival, behind the second ask.
        assert events == [
            ("perform", "hello"),
            ("view", {"total": 0}),
            ("perform", {"double": 5}),
            ("perform", {"log": 5}),
            ("perform", {"double": 7}),
            ("perform", {"log": 7}),
            ("view", {"total": 10}),
            ("view", {"total": 24}),
        ]
