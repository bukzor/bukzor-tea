"""`ratchet drive`: one turn of the driver's loop, for the first ready action, then exit.

The record is the tree as committed at `HEAD`; a run never writes it. The
turn, in order, as in `.claude/must-read.kb/when/driving-the-questions-tree.md`:

1. Lint the record: a problem stops the turn before anything is launched.
   What the working tree holds and `HEAD` does not is never read.
2. The spend limit: none left, or no limit, stops.
3. `next`: the first ready action, or a stop when there is none.
4. Copy the run's view of the record (`view`), and launch `claude -p --agent
   task-ROLE --output-format json`, with the prompt `Your directory: PATH`
   and nothing else, from the current directory, in the box (`box`,
   `launch`): the copy bound at the tree's real path and only PATH writable
   in it, a git directory holding only the view's file givens, and a
   transcript store that only this run and its resume share.
5. Record the run, from the result event: its `session_id` is the agent, and
   what it was billed goes in `billed`.
6. Judge the copy against the record (`judge`): a path the run added that its
   action may add (`lint.WRITE_SETS`) is to be carried; everything else is
   dropped. Lint the record with those additions. If it has problems under the
   run's directory, resume the run's session once (`claude -p --resume
   SESSION --output-format json`, in the same box and copy) with those as the
   prompt, add what the resume was billed to the run's record, keep the
   problems sent in it (`resumed-for`), judge and lint again. Problems
   elsewhere are not the run's, and are not sent to it.
7. Before it carries an `accepted` verdict, rerun the answer's `check` in the
   box, on a throwaway copy of its view of the record plus the additions.
8. Carry: copy the additions into the working tree and commit them by name
   with the run's record, the record over any ignore rule. A run that failed,
   whose additions still fail lint, or whose accepted verdict's check failed
   the rerun has nothing carried. The record is always committed, and lists
   each path dropped and why (`dropped`).

Output is JSON lines. A turn that launched prints one line naming the run
(`ran`, `path`, `record`, `agent`, `minutes`, `tokens`, `dollars`).
Each stop prints a line with `stop` (the reason) and the output that raised it:

  before a launch:  lint, limit, nothing-ready, launch
  after a launch:   lint, check, commit

A `lint` stop holds the problems under the run's directory in `own` and the
rest in `elsewhere` (before a launch, all of them), and `resume-failed`. A
`check` stop holds the rerun's `exit`. After a launch every step is still
taken, so the run's record is committed whatever it left; only then are the
stops printed. Exit 0 if there was none, else 1. Beyond the one resume,
nothing is repaired or retried.
"""

from __future__ import annotations

import datetime
import json
import os
import secrets
import subprocess
import tempfile
from collections.abc import Collection, Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import yaml

from . import derive, git, lint, schemas, tree
from .derive import Action
from .tree import File, Files, Json, Node

type Row = Mapping[str, object]
type Reason = Literal[
    "changed",
    "removed",
    "ignored",
    "not-addable",
    "two-endings",
    "underdefined",
    "run-failed",
    "lint",
    "check",
]

BOXED = Path(__file__).resolve().parents[4] / "bin/boxed"
CHECK = 'cd "$1" && exec ./check'


def now() -> datetime.datetime:
    return datetime.datetime.now().astimezone().replace(microsecond=0)


def run(*argv: str, env: Mapping[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    """Run `argv` to its end, its output captured; stdin is empty, since `claude -p` reads it."""
    return subprocess.run(
        argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, env=env
    )


def launch(root: Path, directory: Path, *args: str) -> list[str]:
    """The command that runs `claude ARGS` for a run on `directory` of the tree at `root`.

    It runs in the box (`bin/boxed`) that the caller's environment names (`box`): a
    copy of the run's view at the tree's path, read-only but for `directory`; its
    file givens; and a transcript store of the run's own, so a resume launched in
    the same box finds the run. Every role writes only in the directory it is
    launched on: propose its `q=`, work and accept their `a=`. A box that fails to
    start is a failed launch; there is no unboxed one.

    The box loads none of the owner's settings, so the permission check would
    refuse a role even its own directory: permissions are skipped, here and
    nowhere else, since the box is what bounds the run. What that leaves open
    is `process-cases.kb/2026-12-15-003-what-the-flag-loses.md`. `--verbose`
    makes `--output-format json` the list of events that `result_event` reads.
    """
    claude = ["claude", "--dangerously-skip-permissions", "--verbose"]
    return [str(BOXED), str(root), str(directory), "--", *claude, *args]


def output(done: subprocess.CompletedProcess[str]) -> Row:
    return {"exit": done.returncode, "stdout": done.stdout, "stderr": done.stderr}


def result_event(stdout: str) -> tuple[bool, Mapping[str, Json] | None]:
    """Whether the run's output shows it started, and its result event if it has one."""
    try:
        events: Json = json.loads(stdout)  # pyright: ignore[reportAny]
    except json.JSONDecodeError:
        return False, None
    if not isinstance(events, list):
        return False, None
    started = any(isinstance(e, Mapping) and e.get("type") == "system" for e in events)
    results = [e for e in events if isinstance(e, Mapping) and e.get("type") == "result"]
    return started or bool(results), results[-1] if results else None


def billed(result: Mapping[str, Json]) -> Mapping[str, int | float]:
    usage = result.get("usage")
    usage = usage if isinstance(usage, Mapping) else {}

    def count(key: str) -> int:
        value = usage.get(key)
        return value if isinstance(value, int) else 0

    cost = result.get("total_cost_usd")
    return {
        "input-tokens": count("input_tokens"),
        "output-tokens": count("output_tokens"),
        "cache-read-input-tokens": count("cache_read_input_tokens"),
        "cache-creation-input-tokens": count("cache_creation_input_tokens"),
        "dollars": cost if isinstance(cost, (int, float)) else 0.0,
    }


def write_run_record(
    directory: Path,
    record: Mapping[str, Json],
    path: Path | None = None,
    taken: Collection[str] = (),
) -> Path:
    """Write `record` at `path`, or as the next `run.ROLE.N.yaml` in `directory` that neither
    exists nor is in `taken`; it must validate."""
    errors = [e.message for e in schemas.validator("run").iter_errors(record)]
    assert not errors, (directory, errors)
    if path is None:
        role = record["role"]
        n = 1
        while (name := f"run.{role}.{n}.yaml") in taken or (directory / name).exists():
            n += 1
        path = directory / name
    _ = path.write_text(yaml.safe_dump(dict(record), sort_keys=False))
    return path


RESUME = """\
`ratchet lint` reports these problems in the tree you just wrote to, one JSON
line each. Correct your own records so that they pass, and change nothing
else: no other file, and no conclusion of yours.

"""


def failure(
    done: subprocess.CompletedProcess[str], result: Mapping[str, Json] | None
) -> dict[str, Json] | None:
    """What a run's record says of its ending in error (`run-failed`), or None if it did not.

    A run that started and printed no result event ended in error.
    """
    if result is None or result.get("is_error") is True or done.returncode != 0:
        said = result.get("result") if result else None
        return {
            "exit": done.returncode,
            "is-error": result.get("is_error") if result else None,
            "result": said if isinstance(said, str) else None,
            "stderr": done.stderr,
        }
    return None


def commit(paths: Sequence[str], message: str) -> Row | None:
    """Commit only `paths`, over any ignore rule, whatever else is staged; a stop if git refuses."""
    for argv in (
        ["git", "add", "--force", "--", *paths],
        ["git", "commit", "--quiet", "-m", message, "--", *paths],
    ):
        done = run(*argv)
        if done.returncode != 0:
            return {"stop": "commit", "command": argv, **output(done)}
    return None


def is_run_record(name: str) -> bool:
    return lint.run_role(name.rsplit("/", 1)[-1]) is not None


def matches(pattern: str, parts: Sequence[str], directory: str, committed: Collection[str]) -> bool:
    """Whether `parts`, a path from the run's `directory`, matches a pattern of `lint.WRITE_SETS`.

    `committed` holds every directory (from the tree's root) that the record has.
    """
    if pattern == lint.OTHER:
        names = lint.RECORDS["q"] | lint.RECORDS["a"]
        nested = any(tree.kind_of(part) for part in parts)
        return not nested and (len(parts) > 1 or parts[0] not in names)
    pieces = pattern.split("/")
    if len(pieces) != len(parts):
        return False
    for n, (piece, part) in enumerate(zip(pieces, parts)):
        if piece.endswith("=*"):
            if not part.startswith(piece[:-1]):
                return False
            if "/".join([directory, *parts[: n + 1]]) in committed:
                return False
        elif piece != part:
            return False
    return True


def part_of(
    action: Action, directory: str, name: str, file: File, committed: Collection[str]
) -> lint.Part | None:
    """The part of the run's ending that the added file `name` belongs to, if any may hold it."""
    if not name.startswith(directory + "/") or file.mode not in ("100644", "100755"):
        return None
    parts = name.removeprefix(directory + "/").split("/")
    if any(p.startswith(".") for p in parts) or parts[-1] in lint.NEVER_ADDED:
        return None
    if is_run_record(name):
        return None
    for part, patterns in lint.WRITE_SETS[action].items():
        if any(matches(pattern, parts, directory, committed) for pattern in patterns):
            return part
    return None


def judge(
    action: Action,
    directory: str,
    record: Files,
    after: Files,
    ignored: Collection[str],
    underdefined: bool,
) -> tuple[dict[str, File], list[tuple[str, Reason]]]:
    """What of a run's copy is carried, and each path dropped with the reason.

    `record` is what the copy held at launch and `after` what it holds now, by
    path from the tree's root; the run was launched for `action` on
    `directory`. Only an addition is ever carried: the file of a part of the
    action's write set (`lint.WRITE_SETS`), not matched by an ignore rule
    (`ignored`), and of the run's one ending. `underdefined` says the work run's
    question has `result-form: null`, so that it may end only in sub-questions.
    """
    dropped: list[tuple[str, Reason]] = []
    for name, file in sorted(record.items()):
        if name not in after:
            dropped.append((name, "removed"))
        elif after[name] != file:
            dropped.append((name, "changed"))
    committed = {"/".join(n.split("/")[:i]) for n in record for i in range(1, n.count("/") + 1)}
    parts: dict[lint.Part, dict[str, File]] = {}
    for name, file in sorted(after.items()):
        if name in record:
            continue
        part = None if name in ignored else part_of(action, directory, name, file, committed)
        if part is None:
            dropped.append((name, "ignored" if name in ignored else "not-addable"))
        else:
            parts.setdefault(part, {})[name] = file

    def marked(part: lint.Part) -> bool:
        mark = lint.ENDINGS[part]
        found = (n.removeprefix(directory + "/").split("/") for n in parts.get(part, {}))
        return any(matches(mark, p, directory, committed) for p in found)

    ended = [part for part in lint.ENDINGS if marked(part)]
    carried: dict[str, File] = {}
    for part, files in parts.items():
        reason: Reason | None = None
        if part in lint.ENDINGS and part not in ended:
            reason = "not-addable"
        elif part in lint.ENDINGS and len(ended) > 1:
            reason = "two-endings"
        elif part == "finding" and action == "work" and underdefined:
            reason = "underdefined"
        if reason is None:
            carried |= files
        else:
            dropped.extend((name, reason) for name in files)
    return carried, dropped


def view(files: Files, directory: str, prefix: str) -> Files:
    """What a run on `directory` sees of the tree whose files are `files`, run records left out.

    A run on a `q=` directory (propose) sees that directory; a run on an `a=` directory (work,
    compose, accept, a check's rerun) sees it and the `question.yaml` beside it. Every run
    sees the tree's `CLAUDE.md`, and the `a=` directory of each answer that a record it sees
    names as a given (`prefix` is the tree's path from the repository's root, as such a given
    names it).
    """

    def under(d: str) -> dict[str, File]:
        return {n: f for n, f in files.items() if n.startswith(d + "/") and not is_run_record(n)}

    seen = {n: files[n] for n in ["CLAUDE.md"] if n in files} | under(directory)
    if tree.kind_of(directory.rsplit("/", 1)[-1]) == "a":
        beside = f"{directory.rsplit('/', 1)[0]}/question.yaml"
        seen |= {beside: files[beside]} if beside in files else {}
    lent: set[str] = set()
    while more := {a for a in given_answers(seen, prefix) if a not in lent}:
        lent |= more
        for answer in more:
            seen |= under(answer)
    return seen


def givens(files: Files) -> list[Mapping[str, object]]:
    """Every given that the question and answer records among `files` name."""
    found: list[Mapping[str, object]] = []
    for name, file in sorted(files.items()):
        if name.rsplit("/", 1)[-1] not in ("question.yaml", "answer.yaml"):
            continue
        try:
            record = tree.parse(name, file.data)
        except ValueError:
            continue
        items = record.get("givens") if isinstance(record, Mapping) else None
        found += [g for g in items if isinstance(g, Mapping)] if isinstance(items, list) else []
    return found


def given_answers(files: Files, prefix: str) -> set[str]:
    """The `a=` directories, from the tree's root, of the answers given in `files`."""
    named = (g.get("answer") for g in givens(files))
    lead = prefix + "/" if prefix else ""
    return {a.removeprefix(lead) for a in named if isinstance(a, str) and a.startswith(lead)}


def given_files(files: Files) -> list[tuple[str, str]]:
    """The `(path, commit)` of each file given in `files`."""
    pairs = ((g.get("path"), g.get("commit")) for g in givens(files))
    return [(p, c) for p, c in pairs if isinstance(p, str) and isinstance(c, str)]


# The environment variables that tell `bin/boxed` what to lend: the copy of the view to bind
# at the tree's path, the git directory holding its givens, and the run whose transcripts the
# box keeps.
COPY, GIT, RUN = "BOXED_COPY", "BOXED_GIT", "BOXED_RUN"


@contextmanager
def box(
    root: Path, record: Files, directory: Path, run: str | None = None
) -> Iterator[tuple[Path, dict[str, str]]]:
    """A throwaway copy of the view of `directory` (`view`) in the tree at `root`, whose files
    are `record`, and the environment for `bin/boxed` that lends that copy, a git directory
    of its file givens only (`git.lend`), and, if `run` names one, the run's own transcripts.
    """
    repo = git.toplevel(root) or root
    prefix = "" if root == repo else str(root.relative_to(repo))
    seen = view(record, str(directory.relative_to(root)), prefix)
    with tempfile.TemporaryDirectory(prefix="ratchet-box-") as scratch:
        copy = Path(scratch) / "tree"
        (copy / directory.relative_to(root)).mkdir(parents=True)
        tree.write_files(copy, seen)
        lent = Path(scratch) / "git"
        git.lend(repo, lent, given_files(seen))
        env = {**os.environ, COPY: str(copy), GIT: str(lent)}
        env = {**env, RUN: run} if run else env
        yield copy, env


def rerun_check(root: Path, files: Files, directory: Path) -> git.CheckRun:
    """`directory`'s check, rerun in the box on a throwaway copy of its view of `files` (the
    tree at `root`): its exit status, None if it cannot run or overruns, and its seconds."""
    with box(root, files, directory) as (copy, env):
        if not os.access(copy / directory.relative_to(root) / "check", os.X_OK):
            return {"exit": None, "seconds": 0.0}
        argv = [str(BOXED), str(root), str(directory), "--", "sh", "-c", CHECK, "check"]
        return git.timed_check([*argv, str(directory)], env=env)


def shown(root_arg: str, root: Node, path: Path) -> str:
    """`path`, beneath the tree's root, as a path from where the tree was named `root_arg`."""
    return os.path.normpath(os.path.join(root_arg, path.relative_to(root.path)))


@dataclass(frozen=True)
class Turn:
    """What a turn knows once it has chosen its action: the record, and where it shows paths."""

    arg: str
    record: Files
    root: Node
    action: Action
    node: Node

    def shown(self, path: Path) -> str:
        return shown(self.arg, self.root, path)

    @property
    def directory(self) -> str:
        return str(self.node.path.relative_to(self.root.path))

    @property
    def question(self) -> Node:
        found = self.node if self.node.kind == "q" else tree.find(self.root, self.node.path.parent)
        assert found is not None, self.node.path
        return found

    def problems(self, files: Files) -> tuple[Sequence[Row], Sequence[Row]]:
        """The problems of the tree that `files` make: those under the run's directory, and the rest."""
        found = lint.lint(tree.from_files(self.root.path, files), git.toplevel(self.root.path))
        rows = [
            (p["path"].is_relative_to(self.node.path), {**p, "path": self.shown(p["path"])})
            for p in found
        ]
        return [r for own, r in rows if own], [r for own, r in rows if not own]


def lint_stop(own: Sequence[Row], elsewhere: Sequence[Row], failed: Row | None) -> Row:
    return {"stop": "lint", "own": own, "elsewhere": elsewhere, "resume-failed": failed}


def choose(root_arg: str) -> Turn | Row:
    """The turn's action on the record at `root_arg`, or the stop that comes before a launch."""
    path = Path(root_arg).resolve()
    record = tree.committed_files(path)
    root = tree.from_files(path, record)
    problems = lint.lint(root, git.toplevel(path))
    if problems:
        return lint_stop(
            [], [{**p, "path": shown(root_arg, root, p["path"])} for p in problems], None
        )
    spend = derive.spend(root)
    if spend["remaining"] is None or spend["remaining"] <= 0:
        return {"stop": "limit", **spend}
    ready = derive.next_actions(root)
    if not ready:
        stalled = [
            {"action": a, "role": derive.ROLE[a], "path": shown(root_arg, root, n.path)}
            for a, n in derive.stalled_actions(root)
        ]
        return {"stop": "nothing-ready", "stalled": stalled}
    action, node = ready[0]
    return Turn(root_arg, record, root, action, node)


def turn(root_arg: str) -> tuple[Sequence[Row], int]:
    """Take one turn on the tree at `root_arg`; return the lines to print and the exit status."""
    chosen = choose(root_arg)
    if not isinstance(chosen, Turn):
        return [chosen], 1
    started = now()
    run = f"{started:%Y%m%dT%H%M%S}-{secrets.token_hex(4)}"
    with box(chosen.root.path, chosen.record, chosen.node.path, run) as (copy, env):
        return launched(chosen, copy, env, started)


def launched(
    t: Turn, copy: Path, env: Mapping[str, str], started: datetime.datetime
) -> tuple[Sequence[Row], int]:
    """Launch the turn's run in the box `env` names, on `copy` of its view, judge it, and carry
    what it may add."""
    role = derive.ROLE[t.action]
    path = t.shown(t.node.path)
    before = tree.read_files(copy)
    argv = launch(
        t.root.path, t.node.path, "-p", "--agent", f"task-{role}", "--output-format", "json"
    )
    argv.append(f"Your directory: {path}")
    try:
        done = run(*argv, env=env)
    except OSError as error:
        return [{"stop": "launch", "command": argv, "error": str(error)}], 1
    began, result = result_event(done.stdout)
    if result is None and not began:
        return [{"stop": "launch", "command": argv, "recorded": False, **output(done)}], 1
    bill = billed(result or {})
    session = result.get("session_id") if result else None
    agent = session if isinstance(session, str) and session else "unknown"

    def run_record(ended: datetime.datetime, bill: Mapping[str, int | float]) -> dict[str, Json]:
        return {
            "role": role,
            "agent": agent,
            "started": started.isoformat(),
            "ended": ended.isoformat(),
            "minutes": round((ended - started).total_seconds() / 60, 2),
            "tokens": sum(v for k, v in bill.items() if k != "dollars"),
            "billed": bill,
            "budget-minutes": derive.budget_minutes(t.question),
            "saw": t.node.digest,
        }

    failed = failure(done, result)
    record = {**run_record(now(), bill), **({"run-failed": failed} if failed else {})}
    written = write_run_record(t.node.path, record, taken=t.node.files)
    name = str(written.relative_to(t.root.path))
    stops: list[Row] = []
    question = t.question.records.get("question.yaml")
    underdefined = isinstance(question, Mapping) and question.get("result-form", "") is None

    def judged() -> tuple[dict[str, File], list[tuple[str, Reason]], Sequence[Row], Sequence[Row]]:
        after = tree.read_files(copy)
        added = [n for n in after if n not in before]
        ignored = git.ignored(t.root.path, added)
        carried, dropped = judge(t.action, t.directory, before, after, ignored, underdefined)
        files = {**t.record, **carried, name: tree.read_file(written)}
        return carried, dropped, *t.problems(files)

    carried, dropped, own, elsewhere = judged()
    resume_failed: Row | None = None
    if own and not failed:
        lines = "".join(json.dumps(p) + "\n" for p in own)
        resume = launch(
            t.root.path, t.node.path, "-p", "--resume", agent, "--output-format", "json"
        )
        resumed = run(*resume, RESUME + lines, env=env)
        _, again = result_event(resumed.stdout)
        more: Mapping[str, int | float] = billed(again) if again else {}
        bill = {k: v + more.get(k, 0) for k, v in bill.items()}
        sent: list[Json] = [{str(k): str(v) for k, v in p.items()} for p in own]
        record = {**run_record(now(), bill), "resumed": True, "resumed-for": sent}
        _ = write_run_record(t.node.path, record, written)
        carried, dropped, own, elsewhere = judged()
        if again is None or failure(resumed, again):
            resume_failed = {"command": resume, **output(resumed)}
    whole: Reason | None = "run-failed" if failed else None
    if whole is None and (own or elsewhere or resume_failed):
        stops.append(lint_stop(own, elsewhere, resume_failed))
        whole = "lint"
    verdict = carried.get(f"{t.directory}/verdict.yaml")
    if whole is None and verdict and verdict_of(verdict) == "accepted":
        status = rerun_check(t.root.path, {**t.record, **carried}, t.node.path)["exit"]
        record = {**record, "check-rerun-exit": status}
        if status != 0:
            stops.append({"stop": "check", "exit": status})
            whole = "check"
    if whole is not None:
        dropped.extend((n, whole) for n in carried)
        carried = {}
    if dropped:
        record = {
            **record,
            "dropped": [{"path": t.shown(t.root.path / n), "reason": r} for n, r in dropped],
        }
    _ = write_run_record(t.node.path, record, written)
    tree.write_files(t.root.path, carried)
    paths = [t.shown(t.root.path / n) for n in [*carried, name]]
    message = f"{t.root.path.name}: {role} {t.directory}"
    if committed := commit(paths, message):
        stops.append(committed)
    ran: Row = {
        **({"run-failed": failed} if failed else {}),
        "ran": role,
        "path": path,
        "record": t.shown(written),
        "agent": record["agent"],
        "minutes": record["minutes"],
        "tokens": record["tokens"],
        "dollars": round(bill["dollars"], 6),
    }
    return [ran, *stops], 1 if stops else 0


def verdict_of(file: File) -> str:
    """The `verdict` a `verdict.yaml` gives, or the empty string if it gives none."""
    try:
        value = tree.parse("verdict.yaml", file.data)
    except ValueError:
        return ""
    verdict = value.get("verdict") if isinstance(value, Mapping) else None
    return verdict if isinstance(verdict, str) else ""
