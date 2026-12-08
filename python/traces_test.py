from collections.abc import Sequence
from typing import Never

import pytest

import ask
import canvas
import counter
from tea import browser, tea
from tea.core import loop, par
from tea.core.core import Anywhere, Machine
from tea.host.testing import Script
from tea.record.record import Vocabulary, from_json, vocabulary
from traces import (
    ASKER_KNOWN,
    ASKER_PERFORMER,
    CANVAS_KNOWN,
    SPEC,
    TRACES,
    Trace,
    key,
    traced,
)

each_trace = pytest.mark.parametrize(
    "trace", TRACES, ids=[str(t.path.relative_to(SPEC)) for t in TRACES]
)


class DescribeTraces:
    @each_trace
    def it_is_on_disk_as_the_python_writes_it(self, trace: Trace):
        assert trace.path.read_text(encoding="utf-8") == trace.text()

    @each_trace
    def it_replays_read_back_from_disk(self, trace: Trace):
        lines = trace.path.read_text(encoding="utf-8").splitlines()
        read = [from_json(line, trace.known) for line in lines]

        assert read
        assert list(trace.divergences(read)) == []


ASK_AND_RUN: Script = ((5000, (ask.Ask(5), key("r"))), (5016, (browser.Frame(),)))
"""An ask, and the canvas run for a frame."""


def beside(first: Vocabulary, second: Vocabulary) -> Vocabulary:
    """What the run of a `MachinePair` of parts of `first` and `second`
    vocabularies may hold.
    """
    return Vocabulary(vocabulary(tea, par, loop).classes, (first, second))


def unwritten[S, M, V](
    program: Machine[S, M, V, Anywhere[ask.Caused]], known: Vocabulary
) -> Trace:
    """A trace of `program` through `ASK_AND_RUN`, never written to disk."""
    return traced("unwritten", "traced", program, ASK_AND_RUN, known, ASKER_PERFORMER)


def divergences(trace: Trace) -> list[object]:
    """Each record of `trace` that its program does not reproduce, once written
    and read back.
    """
    lines = trace.text().splitlines()
    return list(trace.divergences(from_json(line, trace.known) for line in lines))


class DescribePartsWhoseClassesShareABareName:
    """The asker and the canvas each define `View`."""

    def it_reads_each_by_its_place_and_replays(self):
        both = beside(ASKER_KNOWN, CANVAS_KNOWN)

        trace = unwritten(tea.MachinePair(ask.Asker(), canvas.CANVAS), both)

        assert '"shader"' in trace.text()
        assert divergences(trace) == []

    def it_reads_them_at_depth_two(self):
        three = tea.MachinePair(
            counter.Counter(), tea.MachinePair(ask.Asker(), canvas.CANVAS)
        )
        known = beside(vocabulary(counter, tea, par), beside(ASKER_KNOWN, CANVAS_KNOWN))

        assert divergences(unwritten(three, known)) == []

    def it_refuses_a_parent_that_shows_them_unplaced(self):
        trace = unwritten(UNWRAPPING, beside(ASKER_KNOWN, CANVAS_KNOWN))

        with pytest.raises(ValueError, match="View in no place.* rename one"):
            _ = divergences(trace)


def nothing(_: object) -> Sequence[tea.Subscription[Never]]:
    """What a parent with no messages of its own holds of its own."""
    return ()


UNWRAPPING = tea.Parent(
    tea.MachinePair(ask.Asker(), canvas.CANVAS),
    holds=nothing,
    handed=lambda _: (),
    shows=lambda views: (views[0].value, views[1].value),
)
"""The asker and the canvas, as a parent that shows their views unplaced."""
