"""The traces under `spec/*/traces/`: each the records of a monitor of a
program's run, while a host with the program's performers runs it through a
script.

Run from `python/` to write them: `uv run python traces.py`.
"""

from collections.abc import Callable, Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path

import ask
import book
import canvas
import counter
import web
from tea import browser, hosting, tea, testing

SPEC = Path(__file__).parent.parent / "spec"


@dataclass(frozen=True)
class Trace:
    """A file of records: how the Python makes them, the classes they are built
    of, and each that the program they record does not reproduce.
    """

    path: Path
    records: Callable[[], Sequence[testing.Record]]
    known: testing.Vocabulary
    divergences: Callable[[Iterable[testing.Record]], Iterator[testing.Divergence]]

    def text(self) -> str:
        return "".join(f"{testing.as_json(record)}\n" for record in self.records())


def traced[State, Message, View, Caused](
    path: str,
    name: str,
    program: tea.Machine[State, Message, View, Caused],
    script: testing.Script,
    known: testing.Vocabulary,
    performer: hosting.Performs[Caused] = hosting.NOBODY,
) -> Trace:
    """The trace at `path` under `spec/`: the records of `program`'s run,
    monitored as `name`, while a host with `performer` runs it through `script`.
    """
    monitored = tea.Monitor(name, hosting.Running(program))

    def records() -> list[testing.Record]:
        records: list[testing.Record] = []
        with testing.monitoring(name, into=records.append):
            _ = testing.play(monitored, script, performer)
        return records

    return Trace(
        SPEC / path, records, known, lambda trace: testing.replay(monitored, trace)
    )


def doubles(caused: ask.Double, give: hosting.Give) -> None:
    """The asker's doubling, whose result is a `Doubled`."""
    give(ask.Doubled(caused.n, 2 * caused.n))


def notes(_caused: object, _give: hosting.Give) -> None:
    """A note: performing it does nothing, and it has no result."""


ASKER_PERFORMER = (
    hosting.Performer(ask.Double, doubles)
    + hosting.Performer(ask.Hello, notes)
    + hosting.Performer(ask.Log, notes)
)
"""The asker's host modules: one for each class of cause it causes."""


ASKED_TWICE: testing.Script = ((0, (ask.Ask(5), ask.Ask(7))),)
"""Two asks, together, once the asker has started."""

ASKER_KNOWN = testing.vocabulary(ask)
"""What a trace of the asker may hold: the dataclasses of `ask`, and tea's."""


def key(name: str) -> browser.KeyDown:
    return browser.KeyDown(browser.Key(name))


RUN_PAUSE_STEP: testing.Script = (
    (5000, (key("r"),)),  # run
    (5016, (browser.Frame(),)),
    (5032, (browser.Frame(),)),
    (5040, (key(" "),)),  # pause
    (5056, (browser.Frame(),)),  # wait: no subscription held gives a frame, so dropped
    (9000, (key("."),)),  # step, paused
    (9010, (key("r"),)),  # resume: it counts from here
    (9026, (browser.Frame(),)),
)

KEY_AND_FRAME_TOGETHER: testing.Script = (
    (5000, (key("r"),)),
    (5016, (browser.Frame(), key(" "), browser.Frame())),  # one frame, then paused
    (5032, (key("r"), key("."), browser.Frame())),
)

CANVAS_KNOWN = testing.vocabulary(canvas, browser)
"""What a trace of the canvas may hold: the dataclasses of `canvas` and the
browser's, and tea's.
"""


BOOK_PERFORMER = hosting.Performer(
    web.Get, web.answering({book.URL: "Public Opinion, by Walter Lippmann."})
)
"""The book's host module: a table that holds its text."""

CLICKED_UP_UP_DOWN: testing.Script = (
    (0, (counter.Increment(), counter.Increment())),
    (100, (counter.Decrement(),)),
)
"""Two clicks of "+", together, then one of "-"."""

COUNTER_AND_BOOK_KNOWN = testing.vocabulary(counter, book, web)
"""What a trace of the counter beside the book may hold."""


HELD_AGAIN: testing.Script = (
    (0, (testing.Tick(1), testing.Position(0), testing.Position(1))),
    (10, (testing.Poke(), testing.Tick(2), testing.Poke())),
)
"""A tick, and the sample of ticks dropped and taken up again; a poke, at which
the sample, started again, has seen no tick, and so gives nothing; a tick and a
poke, at which it gives that tick.
"""

HELD_AGAIN_KNOWN = testing.FIXTURES_KNOWN
"""What a trace of `HeldAgain` or `HeldAgainWithinAnEvent` may hold."""

TRACES = (
    traced(
        "ask/traces/asked-twice.jsonl",
        "asker",
        ask.Asker(),
        ASKED_TWICE,
        ASKER_KNOWN,
        ASKER_PERFORMER,
    ),
    traced(
        "ask/traces/two-side-by-side.jsonl",
        "askers",
        tea.MachinePair(ask.Asker(), ask.Asker()),
        ASKED_TWICE,
        ASKER_KNOWN,
        ASKER_PERFORMER,
    ),
    traced(
        "canvas/traces/run-pause-step.jsonl",
        "canvas",
        canvas.CANVAS,
        RUN_PAUSE_STEP,
        CANVAS_KNOWN,
    ),
    traced(
        "canvas/traces/key-and-frame-together.jsonl",
        "canvas",
        canvas.CANVAS,
        KEY_AND_FRAME_TOGETHER,
        CANVAS_KNOWN,
    ),
    traced(
        "counter-and-book/traces/clicked-up-up-down.jsonl",
        "counter-and-book",
        tea.MachinePair(counter.Counter(), book.Book()),
        CLICKED_UP_UP_DOWN,
        COUNTER_AND_BOOK_KNOWN,
        BOOK_PERFORMER,
    ),
    traced(
        "held-again/traces/a-tick-then-held-again.jsonl",
        "held-again",
        testing.HeldAgain(),
        HELD_AGAIN,
        HELD_AGAIN_KNOWN,
    ),
    traced(
        "held-again/traces/held-again-within-an-event.jsonl",
        "held-again-within-an-event",
        testing.HeldAgainWithinAnEvent(),
        HELD_AGAIN,
        HELD_AGAIN_KNOWN,
    ),
)


def main() -> None:
    for trace in TRACES:
        _ = trace.path.write_text(trace.text(), encoding="utf-8")


if __name__ == "__main__":
    main()
