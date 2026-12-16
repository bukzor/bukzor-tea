"""Every run's transcripts are kept; their size warns at twice what is expected and stops at ten times.

[!DRAFT] agent-authored 2026-12-16, unit 029 of the trust plan, vetoable. The owner, 2026-12-16:
"I want historical records available for audit and analysis, especially if they're cheap.
Instead throw a warning at 2x the expected total size, error at 10x." Nothing is ever deleted.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from box import boxed
from drive import cases, cli

from test_drive import Put, argv, script, step, tree
from test_drive import put as put  # noqa: F401  the fixture


def snapshot(top: Path) -> list[tuple[str, int]]:
    """Every path beneath `top` with its size, to see that nothing was removed or changed."""
    return sorted((str(p), p.lstat().st_size) for p in top.rglob("*"))


def fill(store: Path, entries: int = 0, size: int = 0) -> None:
    """Put `entries` empty run directories, and a file `size` bytes long, in `store`."""
    for n in range(entries):
        (store / f"20261216T0000{n:02d}-aa").mkdir(parents=True, exist_ok=True)
    if size:
        store.mkdir(parents=True, exist_ok=True)
        with (store / "big.jsonl").open("wb") as out:
            _ = out.truncate(size)


def drive(capsys: pytest.CaptureFixture[str]) -> tuple[int, list[dict[str, object]], str]:
    """One `ratchet drive` turn: its exit status, its JSON lines, and what it wrote to stderr."""
    code = cli.main(["drive"])
    seen = capsys.readouterr()
    return code, [json.loads(line) for line in seen.out.splitlines()], seen.err


# -- where they are and how much there is


def test_transcripts_default_to_a_gitignored_home_of_their_own_not_trash(
    monkeypatch: pytest.MonkeyPatch,
):
    monkeypatch.delenv("BOXED_TRANSCRIPTS", raising=False)
    assert boxed.home() == boxed.MEASURE2 / "transcripts"
    assert "trash" not in boxed.home().parts
    assert boxed.transcripts(Path("/a/b"), "r.1") == boxed.home() / "-a-b" / "r-1"


def test_the_home_is_overridden_by_boxed_transcripts(tmp_path: Path):
    assert boxed.home() == Path(os.environ["BOXED_TRANSCRIPTS"])
    assert boxed.store(tmp_path).parent == boxed.home()


def test_held_counts_files_and_directories_and_bytes(tmp_path: Path):
    (tmp_path / "t" / "run" / "p").mkdir(parents=True)
    _ = (tmp_path / "t" / "run" / "p" / "s.jsonl").write_text("12345")
    got = boxed.held([tmp_path / "t"], 1)
    assert (got.entries, got.size, got.runs) == (3, 5, 1)


def test_nothing_is_held_for_a_store_that_does_not_exist(tmp_path: Path):
    assert boxed.held([tmp_path / "none"], 0).level == "ok"


@pytest.mark.parametrize(
    ("entries", "size", "level"),
    [
        (0, 0, "ok"),
        (2 * boxed.PER_RUN_ENTRIES - 1, 0, "ok"),
        (2 * boxed.PER_RUN_ENTRIES, 0, "warn"),
        (10 * boxed.PER_RUN_ENTRIES - 1, 0, "warn"),
        (10 * boxed.PER_RUN_ENTRIES, 0, "stop"),
        (0, 2 * boxed.PER_RUN_BYTES - 1, "ok"),
        (0, 2 * boxed.PER_RUN_BYTES, "warn"),
        (0, 10 * boxed.PER_RUN_BYTES - 1, "warn"),
        (0, 10 * boxed.PER_RUN_BYTES, "stop"),
    ],
)
def test_either_measure_alone_sets_the_level_for_one_run(entries: int, size: int, level: str):
    assert boxed.Held(1, entries, size).level == level


def test_the_expected_size_grows_with_the_runs_on_record():
    assert boxed.Held(5, 10 * boxed.PER_RUN_ENTRIES - 1, 0).level == "ok"
    assert boxed.Held(5, 10 * boxed.PER_RUN_ENTRIES, 0).level == "warn"
    assert boxed.Held(5, 50 * boxed.PER_RUN_ENTRIES, 0).level == "stop"


def test_a_tree_with_no_run_on_record_is_still_expected_to_hold_one_runs_allowance():
    assert boxed.Held(0, boxed.PER_RUN_ENTRIES, 0).level == "ok"


def test_the_line_says_the_numbers():
    line = boxed.Held(3, 100, 5 * 1024 * 1024).line()
    for text in ("100 files", "3 runs", "18 (", "MiB", "nothing is deleted"):
        assert text in line


def test_a_warning_goes_to_stderr_and_only_from_twice(capsys: pytest.CaptureFixture[str]):
    _ = boxed.warn(boxed.Held(1, 1, 1))
    assert capsys.readouterr().err == ""
    _ = boxed.warn(boxed.Held(1, 2 * boxed.PER_RUN_ENTRIES, 0))
    assert capsys.readouterr().err.startswith("warn: transcripts:")
    _ = boxed.warn(boxed.Held(1, 10 * boxed.PER_RUN_ENTRIES, 0))
    assert capsys.readouterr().err.startswith("stop: transcripts:")


# -- the driver


def test_a_clean_turns_transcripts_are_kept(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(transcript='{"row": 1}\n'))
    code, _lines, err = drive(capsys)
    kept = sorted(boxed.store(tmp_path / "questions").rglob("*.jsonl"))
    assert (code, [p.read_text() for p in kept]) == (0, ['{"row": 1}\n'])


def test_a_failed_turns_transcripts_are_kept(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    script(step(events=[], status=137, transcript='{"row": 1}\n'))
    _ = drive(capsys)
    assert len(list(boxed.store(tmp_path / "questions").rglob("*.jsonl"))) == 1


def test_below_twice_the_expected_a_turn_says_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    fill(boxed.store(tmp_path / "questions"), entries=boxed.PER_RUN_ENTRIES)
    code, _lines, err = drive(capsys)
    assert (code, argv(1) is not None, err) == (0, True, "")


def test_at_twice_the_expected_a_turn_warns_on_stderr_goes_on_and_deletes_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    store = boxed.store(tmp_path / "questions")
    fill(store, entries=2 * boxed.PER_RUN_ENTRIES)
    before = snapshot(store)
    code, lines, err = drive(capsys)
    assert (code, len(lines), argv(1) is not None) == (0, 1, True)
    assert "warn: transcripts:" in err
    assert set(before) <= set(snapshot(store))


def test_the_bytes_alone_warn_too(tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]):
    _ = tree(tmp_path)
    fill(boxed.store(tmp_path / "questions"), size=2 * boxed.PER_RUN_BYTES)
    code, _lines, err = drive(capsys)
    assert code == 0
    assert "warn: transcripts:" in err


def test_at_ten_times_the_expected_a_turn_stops_before_launching_and_deletes_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    store = boxed.store(tmp_path / "questions")
    fill(store, entries=10 * boxed.PER_RUN_ENTRIES)
    before = snapshot(store)
    code, lines, err = drive(capsys)
    assert (code, [line["stop"] for line in lines]) == (1, ["transcripts"])
    assert "stop: transcripts:" in err
    assert lines[0]["entries"] == 10 * boxed.PER_RUN_ENTRIES
    assert lines[0]["expected-entries"] == boxed.PER_RUN_ENTRIES
    assert argv(1) is None
    assert snapshot(store) == before


def test_ten_times_in_bytes_alone_stops_too(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    fill(boxed.store(tmp_path / "questions"), size=10 * boxed.PER_RUN_BYTES)
    code, lines, err = drive(capsys)
    assert (code, [line["stop"] for line in lines], argv(1)) == (1, ["transcripts"], None)


def test_status_warns_at_twice_and_exits_nonzero_at_ten_times_and_deletes_nothing(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path)
    store = boxed.store(tmp_path / "questions")
    assert cli.main(["--root", "questions", "status"]) == 0
    assert capsys.readouterr().err == ""
    fill(store, entries=2 * boxed.PER_RUN_ENTRIES)
    assert cli.main(["--root", "questions", "status"]) == 0
    assert "warn: transcripts:" in capsys.readouterr().err
    fill(store, entries=10 * boxed.PER_RUN_ENTRIES)
    before = snapshot(store)
    assert cli.main(["--root", "questions", "status"]) == 1
    assert "stop: transcripts:" in capsys.readouterr().err
    assert snapshot(store) == before


# -- cases


def stores_for_cases(trash: Path, runs: int, entries: int, size: int) -> list[Path]:
    """`runs` runs in one invocation's record, and a scratch tree's store of that size."""
    cases.records().mkdir(parents=True)
    _ = cases.record_of(trash / "2026-12-16T000000").write_text("{}\n" * runs)
    store = boxed.home() / f"{boxed.name(str(trash))}-2026-12-16T000000-1-questions"
    fill(store, entries=entries, size=size)
    return [store]


@pytest.fixture
def trash(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    found = tmp_path / "trash"
    found.mkdir()
    monkeypatch.setenv("BOXED_TRANSCRIPTS", str(tmp_path / "transcripts"))
    monkeypatch.setattr(cases, "trash", lambda: found)
    return found


def test_cases_expects_what_the_runs_in_every_record_should_take(trash: Path):
    _ = stores_for_cases(trash, runs=4, entries=2 * 4 * boxed.PER_RUN_ENTRIES - 1, size=0)
    got = cases.watch()
    assert (got.runs, got.level) == (4, "ok")


def test_cases_leaves_alone_the_transcripts_of_trees_that_are_not_its_scratch(trash: Path):
    store = boxed.home() / "-somewhere-else-questions"
    fill(store, entries=50 * boxed.PER_RUN_ENTRIES)
    _ = stores_for_cases(trash, runs=1, entries=1, size=0)
    assert cases.watch().level == "ok"


def test_cases_warns_at_twice_and_goes_on(trash: Path, capsys: pytest.CaptureFixture[str]):
    _ = stores_for_cases(trash, runs=1, entries=2 * boxed.PER_RUN_ENTRIES, size=0)
    assert cases.watch().level == "warn"
    assert "warn: transcripts:" in capsys.readouterr().err


def test_cases_stops_at_ten_times_before_launching_and_deletes_nothing(
    trash: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    stores = stores_for_cases(trash, runs=1, entries=10 * boxed.PER_RUN_ENTRIES, size=0)
    before = snapshot(stores[0])

    def launched(*_: object) -> None:
        raise AssertionError("a run was launched")

    monkeypatch.setattr(cases, "run_case", launched)
    monkeypatch.setattr(cases, "scratch_parent", lambda: trash / "2026-12-16T235959")
    assert cases.main([cases.role_cases()[0]]) == 2
    assert "stopped before launching anything" in capsys.readouterr().err
    assert snapshot(stores[0]) == before


def test_a_cases_run_removes_its_scratch_repository_and_not_its_transcripts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setenv("BOXED_TRANSCRIPTS", str(tmp_path / "transcripts"))
    scratch = tmp_path / "trash" / "2026-12-16T000000" / "1"
    (scratch / "questions").mkdir(parents=True)
    store = boxed.transcripts(scratch / "questions", "20261216T000000-aa")
    (store / "p").mkdir(parents=True)
    _ = (store / "p" / "s.jsonl").write_text("{}\n")
    cases.forget(scratch)
    assert not scratch.exists()
    assert (store / "p" / "s.jsonl").read_text() == "{}\n"


def test_an_invocations_record_is_kept_beside_the_transcripts_not_in_trash(trash: Path):
    parent = trash / "2026-12-16T000000"
    assert cases.record_of(parent) == boxed.home() / "runs" / "2026-12-16T000000.jsonl"
    assert not (trash / "2026-12-16T000000" / "runs.jsonl").exists()


def test_a_file_in_the_records_that_is_not_an_invocations_is_not_counted_as_runs(trash: Path):
    _ = stores_for_cases(trash, runs=3, entries=1, size=0)
    _ = (cases.records() / "corpus-accept-tier2-runs.jsonl").write_text("{}\n" * 5)
    assert cases.watch().runs == 3


def test_the_scratch_directory_of_an_invocation_goes_when_empty_and_not_otherwise(trash: Path):
    empty, busy = trash / "2026-12-16T000000", trash / "2026-12-16T000001"
    (busy / "1").mkdir(parents=True)
    empty.mkdir()
    cases.forget_parent(empty)
    cases.forget_parent(busy)
    assert not empty.exists()
    assert (busy / "1").is_dir()
