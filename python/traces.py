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
from tea import browser, tea
from tea.host import Instant
from tea.monitor import Monitor, Record, monitoring
from tea.testing import Give, Host, Script
from tea.trace import Divergence, as_json, replay
from tea.wire import Vocabulary, vocabulary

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
        return "".join(f"{as_json(record)}\n" for record in self.records())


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


def asks(caused: ask.Caused, give: Give) -> None:
    """The asker's host modules: doubling, whose result is a `Doubled`, and
    notes, which do nothing.
    """
    match caused:
        case ask.Double(n):
            give(ask.Doubled(n, 2 * n))
        case ask.Hello() | ask.Log():
            pass


ASKED_TWICE: Script = ((0, (ask.Ask(5), ask.Ask(7))),)
"""Two asks, together, once the asker has started."""

ASKER_KNOWN = vocabulary(ask, tea)
"""What a trace of the asker may hold: the dataclasses of these modules."""


def performs_nothing(caused: Never, _give: Give) -> None:
    """The canvas's host modules: the canvas causes nothing."""
    assert_never(caused)


def key(name: str) -> browser.KeyDown:
    return browser.KeyDown(browser.Key(name))


RUN_PAUSE_STEP: Script = (
    (5000, (key("r"),)),  # run
    (5016, (browser.Frame(),)),
    (5032, (browser.Frame(),)),
    (5040, (key(" "),)),  # pause
    (5056, (browser.Frame(),)),  # wait: the source is not running, so no event
    (9000, (key("."),)),  # step, paused
    (9010, (key("r"),)),  # resume: it counts from here
    (9026, (browser.Frame(),)),
)

KEY_AND_FRAME_TOGETHER: Script = (
    (5000, (key("r"),)),
    (5016, (browser.Frame(), key(" "), browser.Frame())),  # one frame, then paused
    (5032, (key("r"), key("."), browser.Frame())),
)

CANVAS_KNOWN = vocabulary(canvas, browser, tea)
"""What a trace of the canvas may hold: the dataclasses of these modules."""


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
