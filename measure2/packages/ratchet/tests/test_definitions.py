"""The role definitions: one per action the driver launches, each naming the endings the carry
allows that action, so that the definitions and `lint.WRITE_SETS` cannot disagree silently."""

from collections.abc import Mapping
from pathlib import Path
from typing import cast

import pytest
import yaml
from ratchet import drive
from record import derive, lint
from record.derive import Action

DEFINITIONS = drive.MEASURE2 / ".claude/agents"


def frontmatter(path: Path) -> Mapping[str, object]:
    found = cast(object, yaml.safe_load(path.read_text().split("---\n")[1]))
    assert isinstance(found, dict)
    return cast(dict[str, object], found)


def test_there_is_one_definition_per_action_and_no_other():
    names = sorted(p.stem for p in DEFINITIONS.glob("task-*.md"))
    assert names == sorted(f"task-{action}" for action in derive.ROLE)


@pytest.mark.parametrize("action", sorted(derive.ROLE))
def test_a_definition_is_named_for_its_action_and_ends_as_its_write_set_allows(action: str):
    meta = frontmatter(DEFINITIONS / f"task-{action}.md")
    endings = set(lint.WRITE_SETS[cast(Action, action)]) - {"notes"}
    ends_in = meta["ends-in"]
    assert isinstance(ends_in, list)
    assert (meta["name"], set(cast(list[str], ends_in))) == (f"task-{action}", endings)
