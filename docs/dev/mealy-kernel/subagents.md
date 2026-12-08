# The kernel session's sub-agent units

> [!@bukzor] 2026-12-07, sensatim: use sub-agent handoffs for subtasks that do
> not need the coordinator's model.

> [!DRAFT] the list below is agent-authored 2026-12-07, vetoable.

Work the kernel session hands to sub-agents, each a handoff file in
`subagents.kb/`. Two kinds: upkeep of the kernel as built, under the license in
`/CLAUDE.md` ("Licenses on initiative"); and checks that serve a unit the
coordinator gave. The port of the reshaped Python is not here: it waits for the
coordinator's brief.

- [x] [fix the random seed of the law tests](subagents.kb/2026-12-07-001-fixed-test-seed.md)
- For bridge unit 015
  (`63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-015-are-the-landed-par-and-run-still-the-kernels.md`),
  in parallel:
  - [x] [prove the run's congruence in scratch Lean](subagents.kb/2026-12-07-002-run-congruence-proved.md)
  - [x] [test the run of a `Par` against its parts' runs](subagents.kb/2026-12-07-003-run-of-par-tested.md)
- For bridge unit 016
  (`63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-016-does-thinning-hold-through-places.md`),
  in parallel:
  - [x] [prove the skipping lemma in scratch Lean](subagents.kb/2026-12-07-004-skipping-lemma-proved.md)
  - [x] [test three suspected faults](subagents.kb/2026-12-07-005-three-faults-tested.md)
- For bridge unit 017
  (`63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-017-which-premises-hold-if-a-place-is-a-type.md`):
  - [x] [sketch the place beside the event](subagents.kb/2026-12-07-006-place-beside-the-event-sketched.md)
- For bridge unit 021
  (`63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-021-is-an-input-a-view-names-given-to-its-part.md`):
  - [x] [sketch four ways to place an input a view names](subagents.kb/2026-12-07-007-view-inputs-placed-four-ways.md)
- For bridge unit 022
  (`63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-022-is-a-row-of-machines-a-tree-of-pairs.md`):
  - [x] [prove a row of machines is a pair of its first and the rest](subagents.kb/2026-12-08-008-row-of-machines-proved.md)

## Success criteria

- `lake build` passes, and every law of `lake test` agrees, on the pinned
  toolchain.
- `CLAUDE.md`, `claims.md` and `docs/laws.md` say what was run.
- `prettier --prose-wrap always --check` passes on every `.md` touched.
