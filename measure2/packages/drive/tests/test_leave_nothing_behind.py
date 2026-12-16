"""What a turn of the driver and an invocation of `cases` keep, and what bounds it.

[!DRAFT] agent-authored 2026-12-16, unit 027 of the trust plan, vetoable.
"""

from __future__ import annotations

from pathlib import Path

from box import boxed
from drive import cases


def runs_of(tree: Path, names: list[str]) -> list[Path]:
    made = [tree / name for name in names]
    for run in made:
        (run / "-p").mkdir(parents=True)
    return made


def test_a_clean_turns_transcripts_are_removed_and_so_is_the_tree_they_leave_empty(
    tmp_path: Path,
):
    store = runs_of(tmp_path / "tree", ["20261216T000000-aa"])[0]
    boxed.tidy(store, keep=False)
    assert not (tmp_path / "tree").exists()


def test_a_stopped_turns_transcripts_stay_but_a_tree_keeps_only_the_newest_few(tmp_path: Path):
    names = [f"20261216T0000{n:02d}-aa" for n in range(boxed.KEPT + 3)]
    made = runs_of(tmp_path / "tree", names)
    boxed.tidy(made[-1], keep=True)
    assert sorted(p.name for p in (tmp_path / "tree").iterdir()) == names[3:]


def test_a_turn_that_left_no_transcript_leaves_no_empty_directory(tmp_path: Path):
    store = tmp_path / "tree" / "20261216T000000-aa"
    store.mkdir(parents=True)
    boxed.tidy(store, keep=True)
    assert not (tmp_path / "tree").exists()


def test_an_invocation_removes_the_failed_scratch_of_all_but_the_newest_few_earlier_ones(
    tmp_path: Path,
):
    names = [f"2026-12-16T0000{n:02d}" for n in range(cases.KEPT + 3)]
    for name in names:
        (tmp_path / name / "1").mkdir(parents=True)
        (tmp_path / name / "runs.jsonl").write_text("{}\n")
    (tmp_path / "2026-12-16T000000" / "1" / "f").write_text("x")
    now = tmp_path / "2026-12-16T235959"
    cases.prune(now)
    scratch = {p.parent.name for p in tmp_path.glob("*/1")}
    assert scratch == set(names[3:])
    assert all((tmp_path / name / "runs.jsonl").is_file() for name in names)
