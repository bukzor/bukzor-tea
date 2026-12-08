"""Traces drawn at random, of each program of `traces.py`'s `TRACES`: each the
records of the program's run, with its performer, through a script drawn from a
seeded generator, made exactly as `traced` makes a trace. The Lean replays them
(`replay-generated.sh`).

Run from an export of the Python's `python/`, which it imports and changes
nothing of:

    cd trash/<commit>/python && <python> <this file> OUT N SEED

It writes `N` traces of each program to `OUT/<program>/<k>.jsonl`, `k` from 0,
by the name `TeaTrace/Spec.lean` gives the program, into directories it makes;
and prints, for each program, its records, the distinct messages its run was
given, and the `Updated` records that caused an output. Each program draws from
a generator of its own, seeded by `SEED` and its name.

A script is 1 to 16 beats. Before each, the world's clock moves on by 0, 1 or
16 ms, or by up to 5 s; at each, 1 to 4 events happen together. Each event is
`Started()` one time in ten, and otherwise one of the program's own (each
`*_event` below says which): of each class its subscriptions may name, whether
or not it holds that class then. No `Time` is drawn: a reading is the host's,
given before every event, at the clock's time. A row's own events are placed as
`par_test.py`'s `an_event` places them: in no place, or in up to two, each at
index 0, 1, or 2, which is past the row's end.
"""

import json
import random
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))  # the export's `python/`, run from there

import ask  # noqa: E402
import book  # noqa: E402
import canvas  # noqa: E402
import counter  # noqa: E402
import traces  # noqa: E402
import web  # noqa: E402
from tea import browser, tea  # noqa: E402
from tea.core import fixtures  # noqa: E402
from tea.host.host import NOBODY, Performs  # noqa: E402
from tea.host.testing import Script  # noqa: E402
from tea.record.record import Vocabulary  # noqa: E402

type Draw = Callable[[random.Random], object]


def asker_event(rng: random.Random) -> object:
    """`Ask(n)` or `Doubled(n, doubled)`, each number from -2 to 9."""
    if rng.random() < 0.5:
        return ask.Ask(rng.randint(-2, 9))
    else:
        return ask.Doubled(rng.randint(-2, 9), rng.randint(-2, 9))


URLS = (book.URL, web.Url("https://example.com/"))
TEXTS = ("", "Public Opinion, by Walter Lippmann.", "another text")


def counter_and_book_event(rng: random.Random) -> object:
    """`Increment()`, `Decrement()`, `Got(url, text)` or `GetFailed(url)`: the
    URL the book gets, or another; the text the book's performer answers, or
    another, or none.
    """
    return rng.choice(
        (
            lambda: counter.Increment(),
            lambda: counter.Decrement(),
            lambda: web.Got(rng.choice(URLS), rng.choice(TEXTS)),
            lambda: web.GetFailed(rng.choice(URLS)),
        )
    )()


KEYS = (*(b.key for b in canvas.BINDINGS), browser.Key("x"))
"""Each key the canvas binds, and one it does not."""


def canvas_event(rng: random.Random) -> object:
    """`Frame()`, or `KeyDown(key)` of `KEYS`."""
    if rng.random() < 0.5:
        return browser.Frame()
    else:
        return browser.KeyDown(rng.choice(KEYS))


def held_again_event(rng: random.Random) -> object:
    """`Tick(n)`, `Position(x)` or `Poke()`, each number from 0 to 9."""
    return rng.choice(
        (
            lambda: fixtures.Tick(rng.randint(0, 9)),
            lambda: fixtures.Position(rng.randint(0, 9)),
            lambda: fixtures.Poke(),
        )
    )()


def in_places(own: Draw) -> Draw:
    """A row's event: one of `own`, in no place or in up to two, each at index 0,
    1 or 2.
    """

    def event(rng: random.Random, depth: int = 0) -> object:
        if depth < 2 and rng.random() < 0.5:
            return tea.Placed(rng.randrange(3), event(rng, depth + 1))
        else:
            return own(rng)

    return event


@dataclass(frozen=True)
class Program:
    """A program of `TRACES`, as `traced` is handed it, and what its own events
    are drawn from.
    """

    program: tea.Machine[object, object, object, object]
    known: Vocabulary
    own: Draw
    performer: Performs[object] = NOBODY


PROGRAMS = {
    "held-again": Program(
        fixtures.HeldAgain(), traces.HELD_AGAIN_KNOWN, held_again_event
    ),
    "held-again-within-an-event": Program(
        fixtures.HeldAgainWithinAnEvent(), traces.HELD_AGAIN_KNOWN, held_again_event
    ),
    "counter-and-book": Program(
        tea.MachinePair(counter.Counter(), book.Book()),
        traces.COUNTER_AND_BOOK_KNOWN,
        in_places(counter_and_book_event),
        traces.BOOK_PERFORMER,
    ),
    "asker": Program(
        ask.Asker(), traces.ASKER_KNOWN, asker_event, traces.ASKER_PERFORMER
    ),
    "askers": Program(
        tea.MachinePair(ask.Asker(), ask.Asker()),
        traces.ASKER_KNOWN,
        in_places(asker_event),
        traces.ASKER_PERFORMER,
    ),
    "canvas": Program(canvas.CANVAS, traces.CANVAS_KNOWN, canvas_event),
}
"""Each program of `TRACES`, by its monitor's name."""


def a_script(rng: random.Random, own: Draw) -> Script:
    """A script whose events are `Started()` one time in ten, else of `own`."""
    now = 0
    script: list[tuple[int, tuple[object, ...]]] = []
    for _ in range(rng.randint(1, 16)):
        now += rng.choice((0, 1, 16, rng.randrange(5000)))
        events = tuple(
            tea.Started() if rng.random() < 0.1 else own(rng)
            for _ in range(rng.randint(1, 4))
        )
        script.append((now, events))
    return script


def scripts(name: str, seed: int, n: int) -> list[Script]:
    """The `n` scripts of the program `name`, drawn from its generator."""
    rng = random.Random(f"{seed} {name}")
    return [a_script(rng, PROGRAMS[name].own) for _ in range(n)]


def trace(name: str, script: Script) -> str:
    """The trace of the program `name` through `script`, as `traced` makes it."""
    p = PROGRAMS[name]
    return traces.traced(
        f"{name}/generated.jsonl", name, p.program, script, p.known, p.performer
    ).text()


def variety(texts: list[str]) -> str:
    """How many records `texts` hold, how many distinct messages they give (and
    of those, how many are no reading of the clock), and how many `Updated`
    records caused an output.
    """
    records = [json.loads(line) for text in texts for line in text.splitlines()]
    updated = [r["Updated"] for r in records if "Updated" in r]
    messages = {json.dumps(u["message"], sort_keys=True) for u in updated}
    unread = {m for m in messages if not m.startswith('{"Time": ')}
    causing = sum(1 for u in updated if u["caused"])
    return (
        f"{len(records)} records, {len(messages)} distinct messages given "
        f"({len(unread)} of them no `Time`), "
        f"{causing} updates that caused an output"
    )


def main() -> None:
    out, n, seed = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    named = {t.records()[0].monitor for t in traces.TRACES}
    assert named == PROGRAMS.keys(), (named, PROGRAMS.keys())
    for name in PROGRAMS:
        directory = out / name
        directory.mkdir(parents=True)
        texts = [trace(name, script) for script in scripts(name, seed, n)]
        for k, text in enumerate(texts):
            _ = (directory / f"{k}.jsonl").write_text(text, encoding="utf-8")
        print(f"{name}: {n} files, {variety(texts)}")


if __name__ == "__main__":
    main()
