"""T2: no path through `ratchet drive` changes a committed record. `drive.judge` decides what is
an addition against the record as `drive.choose` read it from `HEAD` at the turn's start, and no
lock is held from the choice to the commit; two turns at once both work the same answer, and the
later one's carry (`tree.write_files`, `drive.commit`) overwrites what the earlier committed."""

import json
import threading
from pathlib import Path

from ratchet import drive as drive_module
from .ratchet_trees import SUPPORTED, git
from .test_drive import PROPOSED, Put, tree
from .test_drive import put as put  # the fixture

EVENTS = [
    {"type": "system", "subtype": "init", "session_id": "s-1"},
    {"type": "result", "session_id": "s-1", "is_error": False, "total_cost_usd": 0.25},
]
RUN = f"""\
if mkdir "$STANDIN_LOG/first" 2>/dev/null; then who=first; nap=1; else who=second; nap=3; fi
cd questions/q=x/a=y
printf '#!/bin/sh\\nexit 0 # %s\\n' "$who" > check && chmod +x check
echo '{{"count": 1}}' > result.json
echo '{json.dumps(SUPPORTED)}' > finding.yaml
sleep $nap
echo '{json.dumps(EVENTS)}'
"""


def test_two_turns_at_once_change_no_committed_file(tmp_path: Path, put: Put):
    _ = tree(tmp_path, PROPOSED)
    put("claude", RUN)
    threads = [threading.Thread(target=drive_module.turn, args=("questions",)) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    changed = git(
        tmp_path, "log", "--diff-filter=MDT", "--name-status", "--format=", "--", "questions"
    )
    assert changed == ""
