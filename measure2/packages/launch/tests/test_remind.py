"""The reminders hook: silent until a level is crossed, then one line, each level once; and it
runs inside the real box, as the box shows it.

[!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan, vetoable.
"""

import json
import re
from pathlib import Path

from launch import remind

from test_boxed_launch import World, sh
from test_boxed_launch import pytestmark as box_only  # skipped where there is no box
from test_boxed_launch import world as world  # the fixture


def say(minutes: float, tmp_path: Path, told: float = 30) -> str | None:
    return remind.remind(0.0, told, "s-1", minutes * 60, tmp_path)


def test_the_hook_is_silent_until_half_then_says_each_level_once(tmp_path: Path):
    assert say(14.9, tmp_path) is None
    assert say(15, tmp_path) == "15 of 30 minutes used"
    assert say(20, tmp_path) is None
    assert say(23, tmp_path) == "23 of 30 minutes used"
    assert say(29, tmp_path) is None
    assert say(31, tmp_path) == "31 of 30 minutes used"
    assert say(59, tmp_path) is None


def test_a_level_passed_between_calls_is_said_once_at_the_highest(tmp_path: Path):
    assert say(25, tmp_path) == "25 of 30 minutes used"
    assert say(26, tmp_path) is None


@box_only
def test_the_hook_runs_in_the_box_on_the_systems_python_and_prints_the_harnesss_shape(
    world: World,
):
    hook = "/usr/bin/python3 -I ~/.claude/boxed/remind.py --started 0 --told 1"
    out = json.loads(world.out(*sh(f'echo \'{{"session_id": "s"}}\' | {hook}')))
    assert list(out) == ["hookSpecificOutput"]
    assert out["hookSpecificOutput"]["hookEventName"] == "PostToolUse"
    assert re.fullmatch(r"\d+ of 1 minutes used", out["hookSpecificOutput"]["additionalContext"])
