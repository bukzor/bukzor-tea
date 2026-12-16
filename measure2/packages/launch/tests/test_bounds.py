"""The table of bounds and what reads it: the kill, the cap, the reminders, the machine guard.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.
"""

import json
from pathlib import Path

import pytest
from launch import bounds, worker

# `btrfs filesystem usage -b` on this machine, 2026-12-16 15:00, the lines read.
TODAY = """\
Overall:
    Device size:\t\t      146995253248
    Device unallocated:\t\t       23838101504
    Metadata ratio:\t\t              2.00
    Global reserve:\t\t         299876352\t(used: 0)

Data,single: Size:105947922432, Used:94456688640 (89.15%)

Metadata,DUP: Size:8596226048, Used:5692555264 (66.22%)
"""
# The incident of 2026-12-15, as reported: 1 MiB unallocated, metadata 96% used.
INCIDENT = TODAY.replace("23838101504", "1048576").replace("Used:5692555264", "Used:8252377006")


def test_metadata_left_is_room_in_metadata_less_the_reserve_plus_unallocated_over_the_ratio():
    assert bounds.metadata_left(TODAY) == 8596226048 - 5692555264 - 299876352 + 23838101504 // 2
    assert bounds.metadata_left("Overall:\n") is None


def test_today_passes_the_guard_and_the_incident_would_have_been_refused():
    row = bounds.row("free-metadata", "machine")
    today, incident = bounds.metadata_left(TODAY), bounds.metadata_left(INCIDENT)
    assert today is not None and incident is not None
    assert today >= row["warn-below"]  # pyright: ignore[reportOperatorIssue]
    assert incident < row["stop-below"]  # pyright: ignore[reportOperatorIssue]


def readers(**left: int | None) -> dict[str, bounds.Reader]:
    return {name: (lambda _, n=n: n) for name, n in left.items()}


def lines(record: Path) -> list[dict[str, object]]:
    return [json.loads(x) for x in record.read_text().splitlines()] if record.exists() else []


def test_the_guard_is_silent_when_all_is_well_and_skips_what_does_not_apply(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    plenty = readers(**{"btrfs-metadata": None, "statvfs-bytes": 10**12, "statvfs-entries": None})
    assert bounds.guard("t", tmp_path, plenty) == ("ok", {})
    assert capsys.readouterr().err == ""
    assert lines(bounds.held_back_record()) == []


def test_the_guard_warns_below_one_level_and_refuses_below_the_other_with_the_numbers(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    gib = 1024**3
    low = readers(**{"btrfs-metadata": 2 * gib, "statvfs-bytes": 10**12, "statvfs-entries": 10**6})
    level, left = bounds.guard("t", tmp_path, low)
    assert (level, list(left)) == ("warn", ["free-metadata"])
    assert capsys.readouterr().err == (
        "t: warn: free-metadata: 2.00 GiB left; a warning below 4.00, a refusal below 1.00\n"
    )
    out = readers(**{"btrfs-metadata": 10**12, "statvfs-bytes": 10**12, "statvfs-entries": 10})
    assert bounds.guard("t", tmp_path, out)[0] == "stop"
    assert [(x["by"], x["event"]) for x in lines(bounds.held_back_record())] == [
        ("t", "machine-warned"),
        ("t", "machine-refused"),
    ]


def test_the_kill_and_the_cap_are_read_from_the_table():
    assert bounds.stop("minutes") == 2
    assert worker.cap_args(0.5) == ["--max-budget-usd", f"{0.5 * bounds.stop('dollars'):.6f}"]
    assert worker.cap_args(None) == []


def test_the_reminders_are_one_post_tool_use_hook_with_the_start_and_the_told_minutes():
    flag, settings = bounds.reminders(30, 1000.5)
    (entry,) = json.loads(settings)["hooks"]["PostToolUse"]
    (hook,) = entry["hooks"]
    assert (flag, entry["matcher"], hook["type"]) == ("--settings", "*", "command")
    assert hook["command"] == f"/usr/bin/python3 -I {bounds.REMIND} --started 1000.500 --told 30"
