# `Tea/` follows the Python

> [!DRAFT] agent-authored 2026-12-08 by the kernel session, vetoable. The work
> is the bridge plan's unit 023,
> `63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-023-tea-follows-the-python.md`;
> this file is how the kernel session carries it out.

The Python settled on 2026-12-07, and `/docs/dev/formalization.md` is the
account of it that the Lean is to state: its LEAN_OWES lists what. `Tea/` is
written anew from that account (`docs/decisions.md`, D-019). The kernel session
writes each definition and each theorem's statement; a sub-agent proves. Units
are handoff files in `subagents.kb/`.

## Stage 1: what does not turn on places

- [x] [remove the library of the 2026-12-04 design](subagents.kb/2026-12-08-009-old-tea-removed.md)
- [x] the definitions: `opt` and `each` in `Mealy/Each.lean`; the tea machine
      with `obs`, a subscription's machine, `Run`, `Changes` in `Tea/` (the
      kernel session)
- In parallel, each its own file:
  - [x] [`opt` and `each` are congruences; FILTER moved in](subagents.kb/2026-12-08-010-opt-each-congruences.md)
  - [x] [EQUIV: the spec's two clauses say `obs a ≈ obs b`](subagents.kb/2026-12-08-011-equiv-two-clauses.md)
  - [x] [RUN_CONGR, and FILTER at a run](subagents.kb/2026-12-08-012-run-laws.md)
  - [x] [THINNING, proved](subagents.kb/2026-12-08-013-thinning.md)
  - [x] [`Run` checked against the Python's pinned cases](subagents.kb/2026-12-08-014-run-agrees-with-the-python.md)
  - [x] [RUN_TERM, proved or shown false](subagents.kb/2026-12-08-015-run-is-a-term.md)
- [x] `docs/tea.md`: each theorem the account cites, in the spec's words, with
      its file, name and axioms

Reported to the coordinator on 2026-12-08 (commits `6751a4c..e8d6a3f`:
`lake build` and `lake test` pass on Lean 4.36.0, no `sorry`). Reopened the same
day on the kernel session's own review, for what that left unchecked:

- In parallel:
  - [x] [each output of `Run` checked whole against the Python's](subagents.kb/2026-12-08-016-run-outputs-agree.md)
  - [x] [`changes` and `effects` checked against the Python's](subagents.kb/2026-12-08-017-changes-agree.md)
  - [x] [`Each` and `Sampled` do nothing at an event of none of their sources](subagents.kb/2026-12-08-018-builtin-subscriptions-noop.md)
  - [x] [the spec's wording of a thinning is a thinning](subagents.kb/2026-12-08-019-thinning-in-the-specs-words.md)

## Stage 2: places

Released by the coordinator on 2026-12-08: the Python landed the row at
`aabeb8b`, places as indexes, `MachinePair` the row of two. Read from
`/trash/aabeb8b/`, a clean export of that commit.

- [x] [events have sources and places](subagents.kb/2026-12-08-020-events-have-sources-and-places.md)
- [x] the definitions: the row, a placed subscription, `MachinePair` (the kernel
      session): `Tea/Row.lean`
- [x] [the row's laws, in the build](subagents.kb/2026-12-08-021-the-rows-laws-in-the-build.md):
      PAR_TERM, PAR_CONGR, `row_succ`, `row_one`, `row_congr`
- [x] [a subscription in its place](subagents.kb/2026-12-08-022-a-subscription-in-its-place.md):
      NOOP and THINNING in places
- [x] VIEW_MAP: the click law's check joins the build, as
      `Checks/ViewInputs.lean` (`docs/decisions.md`, D-020)
- [x] [the run of a row](subagents.kb/2026-12-08-023-the-run-of-a-row.md):
      PAR_RUN, stated in `Tea/RowRun.lean` as the Python's test states it
- [x] [a row's run agrees with the Python's](subagents.kb/2026-12-08-024-a-rows-run-agrees-with-the-python.md)

What the account then listed as owed past these (LEAN_OWES, at `ef6a265`):

- [x] [flattening](subagents.kb/2026-12-08-025-a-row-is-the-pair-of-two-rows.md):
      a row is the pair of two rows
- [x] NOOP and THINNING at depth: `run_placing_within`, from `run_placing` twice
- [x] [VIEW_MAP of a row](subagents.kb/2026-12-08-026-a-click-in-a-rows-view.md)

## Stage 3: the traces

The programs in Lean, the wire, and replay of every file under
`/spec/*/traces/`, by `lake test`. Then generated traces too, with their number
said: the check that ties every theorem here to the Python (the coordinator's
review of stage 1).

Released by the coordinator on 2026-12-08, of the Python at `7876410`
(`/trash/7876410/`, a clean export). Since `aabeb8b` the run's rule 5 changed,
the run became a tea machine (`Running`) that the traces are records of, and
`tea/` was cut in three; `Tea/` formalizes `tea/core`.

- [x] [a machine is kept if held throughout](subagents.kb/2026-12-08-027-a-machine-is-kept-if-held-throughout.md):
      `Run` follows the changed rule 5
- [x] `Running`: the run as a tea machine (`Tea/Running.lean`)
- [x] [records, the wire and replay](subagents.kb/2026-12-08-028-records-the-wire-and-replay.md),
      with the two traces of `held-again` replayed
- [x] `lake test` runs the replay each time, and of an export's traces by
      `lake test -- DIR`; `Subscription.samples`, as the Python's at `234ad32`
- [x] [the asker](subagents.kb/2026-12-08-029-the-asker-replayed.md), and two
      side by side
- [x] [the counter beside the book](subagents.kb/2026-12-08-030-the-counter-beside-the-book-replayed.md)
- [x] [the canvas](subagents.kb/2026-12-08-031-the-canvas-replayed.md)
- [x] [generated traces](subagents.kb/2026-12-08-032-generated-traces-replayed.md)
      replayed, their number said

Offered by the coordinator on accepting the stage (2026-12-08), to take or
decline:

- [x] [the fast layer](subagents.kb/2026-12-08-033-the-fast-layer.md): the
      spec's law 7, taken
- [x] [the fast layer, started anywhere](subagents.kb/2026-12-08-034-the-fast-layer-started-anywhere.md):
      the law as the spec restated it at `394500c`, under its premise that the
      source is dense
- [ ] `Parent` (`/python/tea/derived/parent.py`, tentative there): the
      definition from a row, what it holds and causes, and its congruence. Waits
      for the mend of `holds`, which is given the row's state at `bf40c3c`, so
      that the congruence is false
      (`/python/.claude/postbox/from/mealy-kernel/2026-12-08-a-parents-holds-reads-the-rows-state.md`):
      a definition stated now would change its type with the mend
- TRACE_IS_RUN, declined: it would be a theorem about the test's own fold over
  JSON text, restating `replay`'s definition. What it would buy is had by the
  replay's refusing each changed record.

## Success criteria

- At the end of each stage, `lake build` and `lake test` pass on the pinned
  toolchain, with no `sorry`.
- `docs/tea.md` gives, for each theorem the account cites, its statement in the
  spec's words and the output of `#print axioms`.
- `CLAUDE.md`, `claims.md` and `docs/laws.md` say what was run.
