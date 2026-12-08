from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

import pytest

import ask
import canvas
import counter
from tea import browser, par, tea
from tea.machine import Machine
from tea.par import Anywhere
from tea.testing import Script
from tea.trace import from_json
from tea.wire import Vocabulary, vocabulary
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
    """What a `MachinePair` of parts of `first` and `second` vocabularies may hold."""
    return Vocabulary(
        vocabulary(tea, par).classes, {tea.First: first, tea.Second: second}
    )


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
        trace = unwritten(Unwrapping(), beside(ASKER_KNOWN, CANVAS_KNOWN))

        with pytest.raises(ValueError, match="View, which is not a known class"):
            _ = divergences(trace)


type Pair = tea.MachinePair[
    int, ask.Message, ask.View, ask.Caused,
    canvas.State, canvas.Message, canvas.View, canvas.Caused,
]  # fmt: skip
type PairState = tuple[int, canvas.State]
type PairMessage = tea.First[ask.Message] | tea.Second[canvas.Message]
type PairCaused = tea.First[ask.Caused] | tea.Second[canvas.Caused]


@dataclass(frozen=True)
class Unwrapping(
    tea.Machine[PairState, PairMessage, tuple[ask.View, canvas.View], PairCaused]
):
    """The asker and the canvas, held by hand; it shows their views unplaced."""

    @property
    def parts(self) -> Pair:
        return tea.MachinePair(ask.Asker(), canvas.CANVAS)

    @override
    def init(self) -> PairState:
        return self.parts.init()

    @override
    def update(
        self, state: PairState, message: PairMessage
    ) -> tea.Next[PairState, PairCaused]:
        return self.parts.update(state, message)

    @override
    def subscriptions(
        self, state: PairState
    ) -> Sequence[tea.Subscription[PairMessage]]:
        return self.parts.subscriptions(state)

    @override
    def view(self, state: PairState) -> tuple[ask.View, canvas.View]:
        first, second = self.parts.view(state)
        return first.value, second.value
