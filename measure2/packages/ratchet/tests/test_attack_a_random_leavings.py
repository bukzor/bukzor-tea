"""T2, S1, generative: random trees, random leavings of one run, checked against T2.

Each seed builds a random lint-clean tree (answers proposed, worked, holding,
failing, broken or decomposed, nested), commits it, and takes one `drive` turn
whose stand-in run leaves a random mix of what the box lets it leave: edits
to committed records in its writable directory that keep them valid (a field
restated, a finding or verdict flipped, a result changed, a check rewritten),
deleted records, and deleted sub-directories. The run may be resumed once.

Holds iff every committed record the turn changed or removed (the work tree
against the commit before it) shows, in the generous sense of `attack_a`: a
flagging report names it or a directory above it, or `status` gives a node
above it a new state.
"""

import random
import subprocess
from collections.abc import Mapping
from pathlib import Path

import pytest
import yaml
from ratchet import derive, tree as ratchet_tree

from .attack_a import flagged, shown, status
from .ratchet_trees import (
    ACCEPTED,
    ANSWER,
    BROKEN,
    QUESTION,
    REFUTED,
    SUPPORTED,
    git,
    judged,
    worked,
)
from .test_drive import LIMIT, Put, drive, resume, script, step, tree
from .test_drive import put as put  # the fixture

SEEDS = range(40)
STATES = ("proposed", "worked", "holds", "fails", "broken", "decomposed")


def answer_files(rng: random.Random, path: str, depth: int) -> dict[str, object]:
    state = rng.choice(STATES if depth < 2 else STATES[:-1])
    match state:
        case "proposed":
            return {f"{path}/answer.yaml": ANSWER}
        case "worked":
            return {**worked(path, rng.choice([SUPPORTED, REFUTED]))}
        case "holds":
            return {**judged(path)}
        case "fails":
            return {**judged(path, REFUTED)}
        case "broken":
            return {**judged(path, rng.choice([SUPPORTED, REFUTED]), BROKEN)}
        case _:
            parts = [
                question_files(rng, f"{path}/q=s{n}", depth + 1) for n in range(rng.randint(1, 2))
            ]
            return {f"{path}/answer.yaml": ANSWER, **{k: v for p in parts for k, v in p.items()}}


def question_files(rng: random.Random, path: str, depth: int) -> dict[str, object]:
    answers = [answer_files(rng, f"{path}/a=a{n}", depth) for n in range(rng.randint(0, 2))]
    return {f"{path}/question.yaml": QUESTION, **{k: v for a in answers for k, v in a.items()}}


def random_tree(rng: random.Random) -> dict[str, object]:
    roots = [question_files(rng, f"q=r{n}", 0) for n in range(rng.randint(1, 2))]
    files: dict[str, object] = {k: v for r in roots for k, v in r.items()}
    return {"spend-limit.yaml": [{**LIMIT, "tokens": 1_000_000}], **files}


def mutated(name: str, text: str) -> str:
    """`text` changed so that it still parses and obeys its schema."""
    if name == "check":
        return text + "# revised\n"
    if name == "result.json":
        return '{"count": 2}'
    value = yaml.safe_load(text)
    assert isinstance(value, dict)
    record: dict[str, object] = dict(value)  # pyright: ignore[reportUnknownArgumentType]
    flips = {"supported": "refuted", "refuted": "supported", "accepted": "broken"}
    for key in ("finding", "verdict"):
        if key in record:
            record[key] = flips.get(str(record[key]), "accepted")
            return yaml.safe_dump(record, sort_keys=False)
    if "tokens" in record:
        record["tokens"] = int(str(record["tokens"])) + 1
        return yaml.safe_dump(record, sort_keys=False)
    key = next(k for k, v in record.items() if isinstance(v, str))
    record[key] = f"{record[key]} (revised)"
    return yaml.safe_dump(record, sort_keys=False)


def leavings(rng: random.Random, root: Path, writable: Path) -> Mapping[str, str | None]:
    """A random set of edits and deletions under `writable`, as `step` takes them."""
    tracked = git(root, "ls-files", "--", str(writable.relative_to(root))).splitlines()
    dirs = sorted(
        {str(Path(f).parent) for f in tracked} - {str(writable.relative_to(root))},
    )
    out: dict[str, str | None] = {}
    for _ in range(rng.randint(1, 3)):
        kind = rng.choice(["edit", "edit", "delete", "rmdir"] if dirs else ["edit", "delete"])
        if kind == "rmdir":
            out[rng.choice(dirs)] = None
        else:
            name = rng.choice(tracked)
            text = (root / name).read_text()
            out[name] = mutated(Path(name).name, text) if kind == "edit" else None
    return out


@pytest.mark.parametrize("seed", SEEDS)
def test_attack_a_random_leavings(
    tmp_path: Path, put: Put, capsys: pytest.CaptureFixture[str], seed: int
):
    rng = random.Random(seed)
    while True:
        files = random_tree(rng)
        root = tree(tmp_path, files)
        ready = derive.next_actions(ratchet_tree.load(root.resolve()))
        if ready:
            break
        subprocess.run(["git", "-C", str(tmp_path), "rm", "-rq", "questions"], check=True)
    commit = git(tmp_path, "rev-parse", "HEAD")
    _, node = ready[0]
    ops = leavings(rng, tmp_path.resolve(), node.path)
    before = status(capsys)
    script(step(ops), resume())
    _ = drive(capsys)
    changed = git(
        tmp_path,
        "diff",
        "--no-renames",
        "--name-only",
        "--diff-filter=MDT",
        commit,
        "--",
        "questions",
    ).splitlines()
    flags, after = flagged(capsys), status(capsys)
    unshown = [path for path in changed if not shown(path, flags, before, after)]
    assert not unshown, {"ops": sorted(ops), "unshown": unshown}
