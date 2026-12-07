# Upkeep of the kernel as built

> [!@bukzor] 2026-12-07, sensatim: use sub-agent handoffs for subtasks that do
> not need the coordinator's model.

> [!DRAFT] the list below is agent-authored 2026-12-07, vetoable.

Small repairs to the kernel as it stands, inside this directory, under the
license in `/CLAUDE.md` ("Licenses on initiative"). The port of the reshaped
Python is not here: it waits for the coordinator's brief. Each unit is a handoff
file in `upkeep.kb/`, run by a sub-agent; units run one at a time.

- [ ] [fix the random seed of the law tests](upkeep.kb/2026-12-07-001-fixed-test-seed.md)

## Success criteria

- `lake build` passes, and every law of `lake test` agrees, on the pinned
  toolchain.
- `CLAUDE.md`, `claims.md` and `docs/laws.md` say what was run.
- `prettier --prose-wrap always --check` passes on every `.md` touched.
