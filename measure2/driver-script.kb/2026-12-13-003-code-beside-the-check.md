---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - problem-solving-process.kb/design.md
  - problem-solving-process.kb/design.kb/architecture.kb/where-the-producing-code-lives.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-the-surrogate-may-decide-alone.md
  - problem-solving-process.kb/design.kb/requirements.kb/rerunnable-check.md
  - questions/CLAUDE.md
  - .claude/agents/task-work.md
  - packages/ratchet/src/ratchet/lint.py
  - packages/ratchet/tests/test_lint.py
---

# Code a check needs stays beside it, and lint admits it

**Parent:** [the plan](../driver-script.md)

## Problem Statement

The second pass stopped on `stop: lint`. A work run left `measure.py` and
`table.py` beside its `result.json`, and lint's rule `record` rejects any
file in an `a=` directory that is not a named record. That answer's `check`
names `measure.py`: the rule rejects part of a check the process requires
to be rerunnable. The rule is wrong, not the run.

The owner, 2026-12-13, to session 25182370, asked about this stop: "please
develop your understanding and alignment such that you can atteempt such
judgements." So this one is decided by the design sitting, as the agent's,
vetoable:

- An `a=` directory may hold, beside its records, the files its `check`
  runs and the code that produced its `result.json`. Lint stops rejecting
  a regular file there for not being a named record. Named records are
  still validated as now, and what may be a directory there is unchanged.
- No file moves. The two files already there become valid as they are, so
  no record is edited.
- Not built: a named sub-directory for such code. One or two files beside
  the check is the case that has shown; a directory waits for an answer
  that needs it.

Do, in this order:

1. Lint: a test first that an `a=` directory with an extra regular file
   (and a `check` beside it) lints clean, then the change. If the same
   rule also guards `q=` directories or the root, leave those as they are.
   Afterwards `uv run ratchet lint` on the real tree prints nothing
   (reading it is fine; write nothing under `questions/`).
2. `.claude/agents/task-work.md`: one or two sentences in the "Finding"
   way of ending, saying that code the check runs or that produced
   `result.json` is kept beside them, and nothing else is. Read
   `~/.claude/must-read.kb/before/writing-agent-facing-instruction.md`
   first. Keep the body within the 40 lines a tripwire holds it to.
3. `questions/CLAUDE.md`: correct only a sentence this makes false, if any.
4. The ledger; run Skill(llm-claims-kb) first, and state what is, with no
   history of what a file used to say.
   - `where-the-producing-code-lives.md`: the question is answered as
     above. It stays the agent's (`standing: agent`, no `holder:`), with
     the decision marked `[!DRAFT]` agent-authored 2026-12-13, 25182370,
     vetoable, and its ground: the check names the code, and CHECK requires
     the check to rerun. Say what was declined and why (a named
     sub-directory: moving the files edits a record and its check, for a
     tidiness no answer has yet needed).
   - `what-the-surrogate-may-decide-alone.md` stays `standing: open`. Add
     the owner's words, exact and marked `[!@bukzor] 2026-12-13, 25182370`:
     the sentence quoted above, then "i'd do that via qna where you feel
     you lack context." and "you may get my attention via `alert` where
     it's either too uncertain or too expensive to make a mistake." Add,
     as `[!DRAFT]` agent-authored 2026-12-13, 25182370, vetoable, how that
     is practised meanwhile: the design sitting decides a question about
     the process as an agent-standing claim that states what was declined;
     the owner's later ruling on the same claim, set against the draft in
     the claim's history, is the measure SURROGATE_MEASURED asks for, with
     no register of its own; it alerts first where a mistake is costly
     (raising the spend limit, an accepted answer, anything unrepeatable)
     or where it cannot reach the owner's bar.

**Scope (only these files):** `packages/ratchet/src/ratchet/lint.py`,
`packages/ratchet/tests/` , `.claude/agents/task-work.md`,
`questions/CLAUDE.md`, the two claims named, and this file.

## Steps

- [x] 1 Lint: test first, then `lint.py`; `uv run ratchet lint` on the real tree prints nothing
- [x] 2 `.claude/agents/task-work.md`: one sentence in Finding (body 34 lines)
- [x] 3 `questions/CLAUDE.md`: no sentence made false; unchanged
- [x] 4 Ledger: both claims

## Decisions

- Rule: in an `a=` directory a regular file that is not a known record is
  admitted unless its name is run-record shaped (`run.<role>.N.yaml`); a
  run record of the wrong role is still rejected. `q=` and root unchanged.
- Test `unknown-file` (`answer.yml`) is now valid by the brief, so it became
  `role-at-a` (a propose run in an `a=`). `test_drive`'s lint-stop test used
  `stray.txt` to cause a lint error; it now uses `run.propose.9.yaml`.
- The `[!@bukzor]` quote of the sentence from the brief is placed as a third
  callout beside the other two, exact.

## Open Questions

None.

## Final report

- `uv run pytest packages` 71 passed; `black --check` clean; `basedpyright`
  0 errors (125 warnings, as before); `uv run ratchet lint` prints nothing.
- Lint: `packages/ratchet/src/ratchet/lint.py`, tests in
  `packages/ratchet/tests/test_lint.py` and `test_drive.py`.
- Role: `.claude/agents/task-work.md`. Ledger: `PRODUCING_CODE_HOME` now
  `standing: agent`; `SURROGATE_LICENCE` still open, with the owner's words
  and the draft practice.
