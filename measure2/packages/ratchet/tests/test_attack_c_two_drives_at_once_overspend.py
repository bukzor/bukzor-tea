"""T4: spend stays inside the limit. `drive.choose` reads the remaining spend from `HEAD` and
`drive.launched` caps the run at it, with no lock held from the choice to the commit; two
`ratchet drive` turns at once (several sessions work this tree) each launch with the whole
remainder, and both spend it."""

import json
import threading
from pathlib import Path

import pytest

from ratchet import drive as drive_module
from .test_drive import LIMIT, PROPOSED, Put, cli_lines, tree
from .test_drive import put as put  # the fixture

EVENTS = [
    {"type": "system", "subtype": "init", "session_id": "s-1"},
    {"type": "result", "session_id": "s-1", "is_error": False, "total_cost_usd": 0.75},
]


def test_two_turns_at_once_spend_no_more_than_the_limit(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str]
):
    _ = tree(tmp_path, {**PROPOSED, "spend-limit.yaml": [{**LIMIT, "dollars": 1.0}]})
    put("claude", f"sleep 1\necho '{json.dumps(EVENTS)}'")
    ran: list[object] = []

    def turn() -> None:
        try:
            rows, _ = drive_module.turn("questions")
        except Exception as error:  # a crash still spent what it was billed
            rows = [{"crash": repr(error)}]
        ran.extend(rows)

    threads = [threading.Thread(target=turn) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    billed = sum(float(r["dollars"]) for r in ran if isinstance(r, dict) and "ran" in r)
    _, spend = cli_lines(capsys, "spend")
    assert (billed, spend[0]["dollars"]) == (0.75, 0.75), ran
