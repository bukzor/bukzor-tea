"""The real box, `bin/boxed`, as `ratchet drive` calls it: what it keeps of a run between launches."""

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
from box.boxed import BOXED

from record_trees import ANSWER, QUESTION, build, commit_all

PROPOSED = {
    "spend-limit.yaml": [{"by": "owner", "at": "2026-12-13", "ground": "g", "tokens": 1_000_000}],
    "q=x/question.yaml": QUESTION,
    "q=x/a=y/answer.yaml": ANSWER,
}


def test_the_real_box_keeps_a_runs_transcripts_for_its_resume_alone(tmp_path: Path):
    if not (shutil.which("bwrap") and shutil.which("claude")):
        pytest.skip("no bwrap or claude here")
    repo = tmp_path / "repo"
    root = build(repo / "questions", PROPOSED)
    _ = commit_all(repo, "tree")
    transcripts = tmp_path / "transcripts"
    store = "$HOME/.claude/projects"

    def boxed(run: str, script: str) -> str:
        done = subprocess.run(
            [str(BOXED), str(root), str(root / "q=x/a=y"), "--", "bash", "-c", script],
            cwd=repo,
            env={**os.environ, "BOXED_TRANSCRIPTS": str(transcripts), "BOXED_RUN": run},
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
        )
        if done.returncode != 0 and done.stderr.startswith("boxed:"):
            pytest.skip(done.stderr.strip())
        assert done.returncode == 0, done.stderr
        return done.stdout

    _ = boxed("r1", f"echo kept > {store}/s.jsonl")
    assert (boxed("r1", f"cat {store}/s.jsonl"), boxed("r2", f"ls {store}")) == ("kept\n", "")
    kept = [p.relative_to(transcripts) for p in transcripts.rglob("*") if p.is_file()]
    assert kept == [Path(re.sub("[^A-Za-z0-9]", "-", str(root.resolve())), "r1", "s.jsonl")]
