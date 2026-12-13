"""Small record trees for tests: valid records, and a writer that lays them out on disk."""

from __future__ import annotations

import json
import subprocess
from collections.abc import Mapping
from pathlib import Path

import yaml

QUESTION = {"question": "Is it so?", "result-form": "yes or no", "givens": []}
ANSWER = {"claim": "It is so.", "approach": "Count.", "givens": []}
SUPPORTED = {"finding": "supported", "summary": "The count says so."}
REFUTED = {"finding": "refuted", "summary": "The count says not."}
ACCEPTED = {"verdict": "accepted", "check-exit": 0, "tried": ["recount"], "evidence": "Same."}
BROKEN = {"verdict": "broken", "check-exit": 1, "tried": ["recount"], "evidence": "Differs."}
CHECK = "#!/bin/sh\nexit 0\n"


def run(
    role: str, agent: str, tokens: int = 100, dollars: float | None = None
) -> Mapping[str, object]:
    """A run record; with `dollars`, one launched by `ratchet drive`, its tokens all input."""
    record = {
        "role": role,
        "agent": agent,
        "started": "2026-12-13T10:00:00-06:00",
        "ended": "2026-12-13T10:05:00-06:00",
        "minutes": 5,
        "tokens": tokens,
        "budget-minutes": 30,
    }
    if dollars is None:
        return record
    tally = {"output-tokens": 0, "cache-read-input-tokens": 0, "cache-creation-input-tokens": 0}
    return {**record, "billed": {"input-tokens": tokens, **tally, "dollars": dollars}}


def worked(answer: str, finding: Mapping[str, object] = SUPPORTED) -> Mapping[str, object]:
    """The records of a worked answer at directory `answer`."""
    return {
        f"{answer}/answer.yaml": ANSWER,
        f"{answer}/finding.yaml": finding,
        f"{answer}/check": CHECK,
        f"{answer}/result.json": {"count": 1},
        f"{answer}/run.work.1.yaml": run("work", "worker"),
    }


def judged(
    answer: str, finding: Mapping[str, object] = SUPPORTED, verdict: Mapping[str, object] = ACCEPTED
) -> Mapping[str, object]:
    """The records of an answer with a verdict at directory `answer`."""
    return {
        **worked(answer, finding),
        f"{answer}/verdict.yaml": verdict,
        f"{answer}/run.accept.1.yaml": run("accept", "acceptor"),
    }


def holding(answer: str) -> Mapping[str, object]:
    """A question and one answer to it that holds, at `answer`'s parent and `answer`."""
    return {f"{Path(answer).parent}/question.yaml": QUESTION, **judged(answer)}


def build(root: Path, files: Mapping[str, object]) -> Path:
    """Write `files` (path from `root` -> content) and return `root`.

    A string is written as it is; anything else as JSON or YAML by the file's
    suffix. A file named `check` is made executable.
    """
    root.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, str):
            _ = path.write_text(content)
        elif name.endswith(".json"):
            _ = path.write_text(json.dumps(content))
        else:
            _ = path.write_text(yaml.safe_dump(content, sort_keys=False))
        if path.name == "check":
            path.chmod(0o755)
    return root


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True
    )
    return done.stdout.strip()


def commit_all(repo: Path, message: str) -> str:
    """Commit everything under `repo`, making it a repository first if need be; return the hash."""
    if not (repo / ".git").exists():
        _ = git(repo, "init", "--quiet")
        _ = git(repo, "config", "user.name", "test")
        _ = git(repo, "config", "user.email", "test@example.invalid")
        _ = git(repo, "config", "commit.gpgsign", "false")
    _ = git(repo, "add", "--", ".")
    _ = git(repo, "commit", "--quiet", "--allow-empty", "-m", message)
    return git(repo, "rev-parse", "HEAD")
