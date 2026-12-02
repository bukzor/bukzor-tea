from pathlib import Path

import pytest

import canvas
from replay import SPEC, Divergence, replay, replay_file

TRACES = sorted(SPEC.glob("*/traces/*.jsonl"))


class DescribeReplay:
    def it_finds_traces(self):
        assert {path.parent.parent.name for path in TRACES} == {"canvas", "ask"}

    @pytest.mark.parametrize(
        "path", TRACES, ids=lambda path: str(path.relative_to(SPEC))
    )
    def it_replays_every_trace_exactly(self, path: Path):
        assert replay_file(path) is None

    def it_reports_the_first_divergence(self):
        lines = (SPEC / "canvas/traces/hand-written.jsonl").read_text().splitlines()
        lines[6] = lines[6].replace('"time": 56', '"time": 57')

        assert replay(canvas.PROGRAM, lines) == Divergence(
            line=7,
            differed="view",
            ours={"time": 56, "help": False},
            trace={"time": 57, "help": False},
        )

    def it_holds_true_unequal_to_1(self):
        lines = (SPEC / "canvas/traces/hand-written.jsonl").read_text().splitlines()
        lines[7] = lines[7].replace('"help": true', '"help": 1')

        divergence = replay(canvas.PROGRAM, lines)

        assert divergence is not None
        assert (divergence.line, divergence.differed) == (8, "view")
