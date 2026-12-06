from collections.abc import Iterable

import ask
import canvas
from tea import browser, tea


def records[State, Message, View, Command: tea.Command](
    program: tea.Machine[State, Message, View, Command],
    events: Iterable[tea.Event | None],
    *names: str,
) -> list[tea.Record]:
    """What the monitors named `names` record while `program` is given `events`."""
    records: list[tea.Record] = []
    with tea.monitoring(*names, into=records.append):
        state = tea.UNSTARTED
        for event in events:
            state, _ = tea.step(program, state, event)
    return records


ASKS: tuple[tea.Event | None, ...] = (
    None,
    tea.Event(ask.Asks(), 5),
    tea.Event(ask.Doublings(), ask.Doubling(5, 10)),
)

RUN_THEN_STEP: tuple[tea.Event | None, ...] = (
    None,
    tea.Event(browser.KeyDowns(), browser.Key("r")),
    tea.Event(tea.Time(), tea.Instant(5000)),
    tea.Event(browser.Frames(), None),
    tea.Event(tea.Time(), tea.Instant(5016)),
    tea.Event(browser.KeyDowns(), browser.Key(".")),
    tea.Event(tea.Time(), tea.Instant(5020)),
)

ASKER_KNOWN = tea.vocabulary(ask, tea)
CANVAS_KNOWN = tea.vocabulary(canvas, browser, tea)
"""What a trace of each program may hold: the records of these modules."""

STEPPED = tea.Record(
    "clock",
    "update",
    (
        canvas.Running(tea.Instant(5000), canvas.Duration(16)),
        tea.Sample(tea.Instant(5020), "step"),
    ),
    (canvas.Paused(canvas.Duration(36)), ()),
)
"""The clock, running, paused one frame on at 5020."""


class DescribeMonitor:
    def it_records_only_the_monitors_named(self):
        assert {r.monitor for r in records(canvas.CANVAS, RUN_THEN_STEP, "clock")} == {
            "clock"
        }

    def it_writes_a_record_as_a_line_of_json_and_reads_it_back(self):
        line = STEPPED.as_json()

        assert line == (
            '{"monitor": "clock", "function": "update", "arguments": ['
            '{"Running": {"origin": 5000, "shows": 16}}, '
            '{"Sample": {"reading": 5020, "at": "step"}}], '
            '"result": [{"Paused": {"shows": 36}}, []]}'
        )
        assert tea.Record.from_json(line, CANVAS_KNOWN) == STEPPED


class DescribeReplay:
    def it_replays_the_asker_from_its_lines(self):
        lines = [r.as_json() for r in records(ask.ASKER, ASKS, "asker")]
        trace = [tea.Record.from_json(line, ASKER_KNOWN) for line in lines]

        assert {r.function for r in trace} == {
            "init",
            "update",
            "view",
            "subscriptions",
        }
        assert list(tea.replay(ask.ASKER, trace)) == []

    def it_replays_the_canvas_from_its_lines(self):
        lines = [r.as_json() for r in records(canvas.CANVAS, RUN_THEN_STEP, "canvas")]
        trace = [tea.Record.from_json(line, CANVAS_KNOWN) for line in lines]

        assert {r.function for r in trace} == {
            "init",
            "update",
            "view",
            "subscriptions",
        }
        assert list(tea.replay(canvas.CANVAS.program, trace)) == []

    def it_replays_the_clock_alone_and_names_the_one_call_it_does_not_reproduce(
        self,
    ):
        trace = records(canvas.CANVAS, RUN_THEN_STEP, "clock")

        assert list(tea.replay(canvas.Clock(step_ms=canvas.Duration(16)), trace)) == []
        assert list(tea.replay(canvas.Clock(step_ms=canvas.Duration(17)), trace)) == [
            tea.Divergence(STEPPED, (canvas.Paused(canvas.Duration(37)), ()))
        ]
