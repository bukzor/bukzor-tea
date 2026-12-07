"""The traces under `spec/*/traces/`: each the records of a program's monitor,
while a test host runs the program through a script, by a pump.

Run from `python/` to write them: `uv run python traces.py`.
"""

from collections.abc import Callable, Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Never, assert_never

import ask
import canvas
from ask_test import ASKED_TWICE, ASKER_KNOWN, asks
from canvas_test import CANVAS_KNOWN, KEY_AND_FRAME_TOGETHER, RUN_PAUSE_STEP
from tea.host import Instant
from tea.monitor import Divergence, Monitor, Record, monitoring, replay
from tea.pump_test import Give, Host, Script
from tea.wire import Vocabulary

SPEC = Path(__file__).parent.parent / "spec"


@dataclass(frozen=True)
class Trace:
    """A file of records: how the Python makes them, the classes they are built
    of, and each that the program they record does not reproduce.
    """

    path: Path
    records: Callable[[], Sequence[Record]]
    known: Vocabulary
    divergences: Callable[[Iterable[Record]], Iterator[Divergence]]

    def text(self) -> str:
        return "".join(f"{record.as_json()}\n" for record in self.records())


def traced[State, Message, View, Caused](
    path: str,
    program: Monitor[State, Message, View, Caused],
    perform: Callable[[Caused, Give], None],
    script: Script,
    known: Vocabulary,
) -> Trace:
    """The trace at `path` under `spec/`: the records of the monitor `program`,
    while a host whose modules are `perform` runs it through `script`.
    """

    def records() -> list[Record]:
        records: list[Record] = []
        with monitoring(program.name, into=records.append):
            host = Host(program, perform)
            for at, events in script:
                host.now = Instant(at)
                host.happen(*events)
        return records

    return Trace(SPEC / path, records, known, lambda trace: replay(program, trace))


def performs_nothing(caused: Never, _give: Give) -> None:
    """The canvas's host modules: the canvas causes nothing."""
    assert_never(caused)


TRACES = (
    traced("ask/traces/asked-twice.jsonl", ask.ASKER, asks, ASKED_TWICE, ASKER_KNOWN),
    traced(
        "canvas/traces/run-pause-step.jsonl",
        canvas.CANVAS,
        performs_nothing,
        RUN_PAUSE_STEP,
        CANVAS_KNOWN,
    ),
    traced(
        "canvas/traces/key-and-frame-together.jsonl",
        canvas.CANVAS,
        performs_nothing,
        KEY_AND_FRAME_TOGETHER,
        CANVAS_KNOWN,
    ),
)


def main() -> None:
    for trace in TRACES:
        _ = trace.path.write_text(trace.text(), encoding="utf-8")


if __name__ == "__main__":
    main()
