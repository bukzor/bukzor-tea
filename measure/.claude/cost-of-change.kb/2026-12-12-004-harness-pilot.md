---
status: done
required-reading:
  - measure/goals.md
  - measure/clean-room/procedure.md (items 2, 3, 4; "Stages"; "Biggest risks")
  - measure/formalization.cost-of-change.plan.md ("Who does what"; item 3's unit)
  - measure/.claude/cost-of-change.md (item 2, item 4)
  - measure/test/examples/README.md ("Tests and specs beside a pair")
  - measure/test/examples/reads-1/ (its pairs, each with spec.md and tests/, from unit 003)
---

# The reference changer and a pilot of the harness

## Problem Statement

Agent-measured cost of change is the measure's ground truth. This unit
proposes the reference changer (item 2), builds the harness that runs it, and
pilots it (item 4) to measure two things: the noise between repeated runs,
and the tokens each run costs. The pilot comes before any run at scale (the
boss's condition), and its numbers decide how many runs the benchmark needs.

1. **The reference changer, proposed (item 2).** It is a `claude -p` run with
   a fixed model, prompt, tools (read, edit, search, run the tests) and turn
   limit. It must load nothing of this user's setup: no `CLAUDE.md` from any
   parent directory or from `~`, no skills, no hooks, no MCP servers. Find the
   flags that isolate it (`claude --help`), run it in a directory outside
   this repository (under `~/trash/cost-of-change/`), and check its
   transcript to confirm that nothing leaked in. Default model: `sonnet`.
   Write the proposal, with any alternative you would argue for, in
   `measure/harness/REFERENCE.md`, as a stipulation for the owner to rule
   on.
2. **The harness, in `measure/harness/`** (Python, run with `uv run`). Given a
   pair, a side and a change, it:
   - copies the side's code and its tests into a fresh run directory;
   - gives the reference changer the change request;
   - after the run, checks the result with the change's acceptance tests,
     which the agent never sees;
   - records success, the tokens read and written (input, output and cache,
     each separately, from the run's JSON), turns and wall time, one JSON
     line per run in `measure/harness/runs/<pilot>.jsonl`.
3. **Changes for the pilot.** Choose 2 pairs from reads-1 whose sides differ
   clearly in structure. For each, write 2 changes as `measure/harness/changes/<pair>/<change>/`:
   `request.md`, a change to `spec.md`'s requirements in a sentence or two,
   the same for both sides; and `accept/<side>/test_*.py`, the updated tests.
   A change must be one that a maintainer could plausibly ask for, and must
   not favour either side by its wording.
4. **The pilot.** 2 pairs × 2 changes × 2 sides × 5 repetitions = 40 runs.
   Report for each cell the median and spread of tokens, and the success
   rate. Report the noise margin: the smallest difference between sides that
   exceeds run-to-run spread, as procedure item 4 defines. Stop and report
   if any run exceeds 300k tokens in total, or if the first 4 runs show the
   isolation failing.
5. **The estimate.** Using the pilot's numbers, estimate the runs and the
   tokens that the benchmark needs (items 5 and 8 over the 71 pairs, with
   the repetitions that the noise demands) to show dominance at the measured
   margin. Write it in `measure/harness/PILOT.md` with the pilot's results.
   The boss puts it to the owner.

The pairs' tests named `test_differ_*` pin one side's form (a helper, a
constant present or absent), not a requirement: the harness neither gives
them to the agent nor counts them, so select tests with `-k "not differ"`.

File list: `measure/harness/**`, this file; scratch in `~/trash/cost-of-change/`.
Do not change the pairs, their specs or their tests; if a test is wrong,
note it in Open Questions. Commit (not pushing), as the protocol says.

## Steps

- [x] Isolation found and checked: probes in `~/trash/cost-of-change/probe-{1,2,3}`.
- [x] Harness (`measure/harness/harness.py`), its test, two smoke runs.
- [x] Changes for 2 pairs; acceptance tests red on each side, green on a
      hand-made solution (`trash/harness-verify/verify.py`).
- [x] Pilot `pilot-1`, 40 runs; `jar` replaced by `caption-without-colon`.
- [x] REFERENCE.md, PILOT.md (with the coordinator's size estimate).

## Decisions

- Pairs: `bundle-or-split--3-users-need-both--library` (two helpers or one
  bundled) and `four-steps-whole-or-split--whole-codebase` (four functions
  and a composer, or one function). Both keep one public API across sides,
  so each change's acceptance tests are the same file for `a` and `b`.
- The run directory drops each test module's docstring ("through side a's
  API") as well as `test_differ_*`: it names the side and the spec.
- Bash is allowed whole. With `Bash(pytest:*)` only, smoke run 6df159ae
  had a compound command denied and then never ran the tests.
- The changer gets no `spec.md` (its "Where the sides differ" would leak);
  the request and the tests are its requirements.
- `jar` (a new function) was not one decision by `decision.rule.md`; its
  runs moved to `runs/pilot-1.superseded.jsonl`.

## Open Questions

- Context tokens as the unit is item 3, `simple-f11n`'s by the plan;
  PILOT.md proposes it, and it needs their word.
- `--bare` would drop the account email still injected under login, but
  needs an API key the owner holds (REFERENCE.md, alternatives).
- No requirement test of the pairs looked wrong.

## Final report

All checks pass: `harness_test.py`; each change's acceptance tests fail on
each original side and pass on a hand-made solution; 40/40 runs had no
isolation problem. `pnpm run check` is not clean, none of it mine: 56
failures, the known `checker/excluded-file` and 55 under
`test/examples/moves/`, whose untracked `tests/` and `spec.md` (units
001-002, in flight) the scorer reads as cases.

Results: `measure/harness/REFERENCE.md` (the stipulation, isolation and its
evidence), `measure/harness/PILOT.md` (the results, margin, size estimate
and benchmark estimate), `measure/harness/runs/pilot-1.jsonl`.

In short: the margin is 525 context tokens (4,459 total); 1 of 4 side
differences clears it (`longer-cool`, where side a's public `cool` makes
the changer search for callers); the noise swamps the rest, and differences
would clear it at about 300 lines per side. The benchmark at 5 repetitions
is 24,140 runs, 700M tokens, about $460.

Deviations: Bash allowed whole, not just the test runner (Decisions); the
changer reads no `spec.md`; a fifth change, `jar`, was dropped for the added
one-decision constraint, its runs kept apart.

Left outside the repository: run directories and probes under
`~/trash/cost-of-change/`; a transcript per run in `~/.claude/projects/`
(`-home-bukzor-trash-cost-of-change-*`, copied into each run directory);
one `.git` that the owner's `git` wrapper relocated to
`~/.local/state/git-localhost-store/` in the first smoke run, before the
harness used `/usr/bin/git`.
