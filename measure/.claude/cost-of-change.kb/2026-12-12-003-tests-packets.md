---
status: done
required-reading:
  - measure/goals.md
  - measure/simpler.md (COST_OF_CHANGE, TESTS_READ)
  - measure/test/examples/README.md ("Tests and specs beside a pair": the layout, your interface)
  - ~/.claude/must-read.kb/before/writing-tests.md
---

# Specs and tests beside the judged pairs: measure/test/examples/held-out/, premise-test/ and reads-1/ (16 pairs)

## Problem Statement

The measure's ground truth is becoming agent-measured cost of change
(`measure/clean-room/procedure.md`), whose changes are made against each
pair's requirements and checked by its tests. No judged pair has either yet.

For every pair in your scope (measure/test/examples/held-out/, premise-test/ and reads-1/ (16 pairs)), write `spec.md` and `tests/<side>/`,
laid out exactly as the README section says.

- **The judged code is byte-identical.** Change nothing in any side's
  directory, nor any other existing file. `git status` at the end shows only
  new files under your pairs, plus this file.
- **spec.md** states the behaviours both sides have, as requirements any
  acceptable variant meets, in a few lines: inputs, outputs, cases, errors
  where the code defines them. Write it from what the code does, not from what
  it ought to do. Where the sides differ in observable behaviour, say so
  under a heading "Where the sides differ" and test each side as it is.
- **tests/<side>/** check those requirements through that side's API, the
  same requirements for both sides. Cover every case the code tells apart
  (each branch's outcome), as an agent changing the code would need. Keep
  them plain pytest, no fixtures beyond what importing the side needs.
- Each side passes alone: `uv run pytest -q <pair>/tests/<side>` from the
  repository root. If two sides' modules share a name, a per-side
  `conftest.py` that puts that side's directory on `sys.path` is fine.
- At the end, from `measure/`, `pnpm run check` is as clean as before (17
  todos are known), and `pnpm run record:examples` changes no tracked file.

File list: `spec.md` and `tests/**` under each pair in your scope, and this
file. Commit them (not pushing), as the protocol says.

## Steps

## Decisions

## Open Questions

## Final report

16 pairs (held-out 8, premise-test 2, reads-1 6) each have `spec.md` and
`tests/{a,b}/` (a per-side `conftest.py` puts that side on `sys.path`, since
both sides' modules are `pkg.<name>`). Every side passes alone, 0 failures.
Tests check the shared entry point on each branch outcome, then the
side-specific helpers or names under "Where the sides differ" (`test_differ_*`).
Notes: `four-steps` a has dead-through-`firing` branches, tested only via a's
helpers; `postage` has different APIs, so side b's tests adapt it; the `blind/`
copies in reads-1 and `held-out/` non-pair files were left alone.
`pnpm run check` fails in `checker/excluded-file` (legacy.py), outside the
scope and touching none of the new files.
