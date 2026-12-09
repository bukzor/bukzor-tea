"""The canvas run unmonitored, monitored through its markers, and monitored by
name as `python/tea` does it today; and every trace under `spec/` remade
through the markers. Run from `python/`, with `python/` and this directory on
the path. Each check prints what it compared, and fails by assertion.
"""

from pathlib import Path

from tap import monitored, recording

import ask
import book
import canvas
import counter
import traces
from tea import tea
from tea.core import fixtures
from tea.core.core import Machine, Running
from tea.host.host import NOBODY, Performs
from tea.host.testing import Script, play
from tea.record.record import Monitor, Record, Updated, as_json, monitoring

SPEC = Path(traces.__file__).parent.parent / "spec"
SCRIPT = traces.RUN_PAUSE_STEP


def check_the_canvas() -> tuple[list[Record], list[Record]]:
    """The canvas's run unmonitored and monitored give the same world, and the
    markers' records are those that monitoring by name gives today.
    """
    plain = play(Running(canvas.CANVAS), SCRIPT)
    run: list[Record] = []
    clock: list[Record] = []
    root = Monitor("canvas", Running(canvas.CANVAS))
    world = play(monitored(root, {"canvas": run.append, "clock": clock.append}), SCRIPT)
    assert (world.held, world.shown) == (plain.held, plain.shown)

    by_name_run: list[Record] = []
    with monitoring("canvas", into=by_name_run.append):
        _ = play(root, SCRIPT)
    by_name_clock: list[Record] = []
    with monitoring("clock", into=by_name_clock.append):
        _ = play(Running(canvas.CANVAS), SCRIPT)
    assert (run, clock) == (by_name_run, by_name_clock)
    print(
        f"canvas: same world; {len(run)} run and {len(clock)} clock records, as by name"
    )
    return run, clock


def check_the_strict_reading(run: list[Record], clock: list[Record]) -> None:
    """Stepped as a strict mealy machine at the run's events, the canvas gives
    the run's outputs and the clock's records, with no sink outside a step.
    """
    machine, first = recording(canvas.CANVAS, frozenset({"clock"}))
    records = [*first.records]
    outputs: list[object] = []
    for record in run:
        if isinstance(record, Updated):
            machine, (stepped,) = machine.step(record.message)
            records += stepped.records
            outputs.append(stepped.outputs)
    assert records == clock, (records, clock)
    assert outputs == [r.caused for r in run if isinstance(r, Updated)]
    print(f"strict: {len(outputs)} steps, {len(records)} clock records, as the host's")


def check_the_trace[S, M, V, C](
    path: str,
    name: str,
    program: Machine[S, M, V, C],
    script: Script,
    performer: Performs[C] = NOBODY,
) -> None:
    """The trace at `path` under `spec/`, made through the markers, is the file
    on disk: `traces.traced`, with a sink handed in.
    """
    records: list[Record] = []
    root = monitored(Monitor(name, Running(program)), {name: records.append})
    _ = play(root, script, performer)
    text = "".join(f"{as_json(record)}\n" for record in records)
    assert text == (SPEC / path).read_text(encoding="utf-8"), path
    print(f"trace: {path}, {len(records)} records, the same")


def check_the_traces() -> None:
    asker, askers = ask.Asker(), tea.MachinePair(ask.Asker(), ask.Asker())
    twice, performer = traces.ASKED_TWICE, traces.ASKER_PERFORMER
    check_the_trace("ask/traces/asked-twice.jsonl", "asker", asker, twice, performer)
    check_the_trace(
        "ask/traces/two-side-by-side.jsonl", "askers", askers, twice, performer
    )
    for path, script in (
        ("canvas/traces/run-pause-step.jsonl", traces.RUN_PAUSE_STEP),
        ("canvas/traces/key-and-frame-together.jsonl", traces.KEY_AND_FRAME_TOGETHER),
    ):
        check_the_trace(path, "canvas", canvas.CANVAS, script)
    check_the_trace(
        "counter-and-book/traces/clicked-up-up-down.jsonl",
        "counter-and-book",
        tea.MachinePair(counter.Counter(), book.Book()),
        traces.CLICKED_UP_UP_DOWN,
        traces.BOOK_PERFORMER,
    )
    held = "held-again/traces"
    again = traces.HELD_AGAIN
    check_the_trace(
        f"{held}/a-tick-then-held-again.jsonl",
        "held-again",
        fixtures.HeldAgain(),
        again,
    )
    check_the_trace(
        f"{held}/held-again-within-an-event.jsonl",
        "held-again-within-an-event",
        fixtures.HeldAgainWithinAnEvent(),
        again,
    )


def main() -> None:
    run, clock = check_the_canvas()
    check_the_strict_reading(run, clock)
    check_the_traces()


if __name__ == "__main__":
    main()
