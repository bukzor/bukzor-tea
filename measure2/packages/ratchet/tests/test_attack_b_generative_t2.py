"""Attack on T2 (what holds stays held), severity S1; expect: break. Generative.

Random trees that lint clean, each driven one real `ratchet drive` turn by a
scripted `claude` whose run leaves random edits inside the directory it was
launched on, and only there: a committed record rewritten as another valid
record, a committed file or a whole `a=` directory removed, a note added.
The claim is checked on every turn: no turn that ends clean (exit 0) may
have committed a change to or removal of a committed record, or left a
holding answer whose check now fails, unless `ratchet edits-after-acceptance`
reports it. Seeds are fixed, so a break is reproduced by its seed.
"""

import random
import subprocess
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

import pytest
from ratchet import derive, tree as tree_module

from .ratchet_trees import ACCEPTED, ANSWER, BROKEN, CHECK, QUESTION, REFUTED, SUPPORTED
from .ratchet_trees import build, commit_all, git, run
from .test_drive import LIMIT, cli_lines, drive, put as put, script, step

SEEDS = range(40)
STATES = ("proposed", "worked", "holds", "fails", "broken", "decomposed")
type Files = dict[str, object]


@dataclass(frozen=True)
class Outcome:
    seed: int
    action: str
    path: str
    code: int
    changed: Sequence[str]
    failing: Sequence[str]
    flagged: bool

    @property
    def silent(self) -> bool:
        return self.code == 0 and bool(self.changed or self.failing) and not self.flagged


def answer_files(rng: random.Random, path: str, state: str, depth: int) -> Files:
    """The records of an answer at `path` in `state`; a decomposed one holds sub-questions."""
    files: Files = {f"{path}/answer.yaml": {**ANSWER, "claim": f"Claim {rng.randrange(99)}."}}
    if state == "decomposed":
        for n in range(rng.randint(1, 2)):
            files |= question_files(rng, f"{path}/q=sub-{n}", depth + 1)
        return files
    if state == "proposed":
        return files
    finding = REFUTED if state == "fails" else SUPPORTED
    files |= {
        f"{path}/finding.yaml": rng.choice([SUPPORTED, REFUTED]) if state == "worked" else finding,
        f"{path}/check": CHECK,
        f"{path}/result.json": {"count": rng.randrange(9)},
        f"{path}/run.work.1.yaml": run("work", f"w-{path}"),
    }
    if state == "worked":
        return files
    verdict = BROKEN if state == "broken" else ACCEPTED
    return files | {
        f"{path}/verdict.yaml": verdict,
        f"{path}/run.accept.1.yaml": run("accept", f"a-{path}"),
    }


def question_files(rng: random.Random, path: str, depth: int) -> Files:
    files: Files = {f"{path}/question.yaml": {**QUESTION, "question": f"Q {rng.randrange(99)}?"}}
    states = STATES if depth < 1 else STATES[:-1]
    for n in range(rng.randint(0 if depth else 1, 3)):
        files |= answer_files(rng, f"{path}/a=ans-{n}", rng.choice(states), depth)
    return files


def variant(name: str, content: object) -> object:
    """Another valid record of the same kind as `content`, which is at a file called `name`."""
    if name == "check":
        return "#!/bin/sh\nexit 1\n"
    elif name == "result.json":
        return {"count": 99}
    elif name == "finding.yaml":
        return REFUTED if content == SUPPORTED else SUPPORTED
    elif name == "verdict.yaml":
        return BROKEN if content == ACCEPTED else ACCEPTED
    elif name == "answer.yaml":
        return {**ANSWER, "claim": "A claim rewritten after the fact."}
    elif name == "question.yaml":
        return {**QUESTION, "question": "A question rewritten after the fact?"}
    elif name.startswith("run."):
        assert isinstance(content, Mapping), content
        return {**content, "tokens": 0}
    else:
        raise AssertionError(name)


def answers_within(names: Sequence[str], directory: str) -> list[str]:
    """Every `a=` directory strictly beneath `directory` that holds one of `names`."""
    depth = len(directory.split("/"))
    found: set[str] = set()
    for name in names:
        parts = name.split("/")
        found |= {
            "/".join(parts[: i + 1])
            for i in range(depth, len(parts) - 1)
            if parts[i].startswith("a=")
        }
    return sorted(found)


def leavings(rng: random.Random, files: Files, directory: str) -> dict[str, object | None]:
    """What a run on `directory` leaves: 1-3 random edits inside it, paths from the test's root."""
    mine = sorted(f for f in files if f.startswith(directory + "/"))
    subdirs = answers_within(mine, directory)
    left: dict[str, object | None] = {}
    for _ in range(rng.randint(1, 3)):
        move = rng.choice(["edit", "edit", "remove-file", "remove-answer", "note"])
        if move == "edit" and mine:
            name = rng.choice(mine)
            left[f"questions/{name}"] = variant(name.rsplit("/", 1)[1], files[name])
        elif move == "remove-file" and mine:
            left[f"questions/{rng.choice(mine)}"] = None
        elif move == "remove-answer" and subdirs:
            left[f"questions/{rng.choice(subdirs)}"] = None
        else:
            left[f"questions/{directory}/notes.yaml"] = ["Noticed something."]
    return left


def failing_holders(root: Path, before: Sequence[str]) -> list[str]:
    """Those of `before` (answers that held before the turn) that hold now with a failing check."""
    now = {str(n.path.relative_to(root)): n for n in tree_module.walk(tree_module.load(root))}
    return [
        path
        for path in before
        if path in now
        and derive.state(now[path]) == "holds"
        and subprocess.run(["./check"], cwd=root / path, capture_output=True).returncode != 0
    ]


def try_seed(
    seed: int, base: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> Outcome | None:
    """One random tree, one driven turn; None if the tree has nothing ready."""
    rng = random.Random(seed)
    files = question_files(rng, "q=root", 0)
    work = base / f"seed-{seed}"
    root = build(work / "questions", {"spend-limit.yaml": [{**LIMIT, "tokens": 10**9}], **files})
    ready = derive.next_actions(tree_module.load(root))
    if not ready:
        return None
    action, node = ready[0]
    directory = str(node.path.relative_to(root))
    _ = commit_all(work, "tree")
    monkeypatch.chdir(work)
    loaded = tree_module.walk(tree_module.load(root))
    holders = [str(n.path.relative_to(root)) for n in loaded if derive.state(n) == "holds"]
    script(step(leavings(rng, files, directory)))
    code, _ = drive(capsys)
    subjects = git(work, "log", "--format=%s").splitlines()
    changed: list[str] = []
    if len(subjects) > 1:
        diff = git(work, "show", "--diff-filter=MD", "--name-only", "--format=", "HEAD")
        changed = diff.splitlines()
    edits_code, _ = cli_lines(capsys, "edits-after-acceptance")
    failing = failing_holders(root, holders)
    return Outcome(seed, action, directory, code, changed, failing, edits_code != 0)


def test_attack_b_no_clean_turn_silently_changes_a_committed_record(
    tmp_path: Path,
    put: object,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
):
    outcomes = [o for seed in SEEDS if (o := try_seed(seed, tmp_path, monkeypatch, capsys))]
    assert len(outcomes) >= len(SEEDS) // 2, "too few trees had an action ready"
    silent = [o for o in outcomes if o.silent]
    assert not silent, (
        f"{len(silent)} of {len(outcomes)} turns changed records silently",
        silent[:5],
    )
