from collections.abc import Iterable

import canvas
from tea import browser, tea


def records[State, Message, View, Caused](
    program: tea.Machine[State, Message, View, Caused],
    events: Iterable[object],
    *names: str,
) -> list[tea.Record]:
    """What the monitors named `names` record while `program` is given `events`."""
    records: list[tea.Record] = []
    with tea.monitoring(*names, into=records.append):
        state = tea.UNSTARTED
        for event in events:
            state, _ = tea.step(program, state, event)
    return records


RUN_THEN_STEP = (
    None,
    tea.Sample(tea.Time(tea.Instant(5000)), browser.KeyDown(browser.Key("r"))),
    tea.Sample(tea.Time(tea.Instant(5016)), browser.Frame()),
    tea.Sample(tea.Time(tea.Instant(5020)), browser.KeyDown(browser.Key("."))),
)

CANVAS_KNOWN = tea.vocabulary(canvas, browser, tea)
"""What a trace of the canvas may hold: the dataclasses of these modules."""

STEPPED = tea.Record(
    "clock",
    "update",
    (
        canvas.Running(tea.Instant(5000), canvas.Duration(16)),
        tea.Sample(tea.Time(tea.Instant(5020)), "step"),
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
            '{"Sample": {"reading": {"Time": {"now": 5020}}, "at": "step"}}], '
            '"result": [{"Paused": {"shows": 36}}, []]}'
        )
        assert tea.Record.from_json(line, CANVAS_KNOWN) == STEPPED
