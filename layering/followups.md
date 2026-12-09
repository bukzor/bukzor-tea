# Follow-ups to the probe and the cases

> [!DRAFT] agent-authored 2026-12-09 by the session `python-layering`, which
> coordinates this plan, from the owner's answers of that day.

## Goal

Five pieces of work the owner asked for or accepted, each small and apart:

- The Lean model of [the policy](policy.md): which rules bear which benefit,
  proved (accepted: "The Lean model of the policy next?").
- Whether a monitor can be a no-op at one layer and a machine at another, in
  `python/tea` as it stands (the owner's "lasagna").
- The parked Python probes kept in step with the policy (PARKED: mothballed,
  not frozen).
- Kids' finance under a change to a type's operations, the one event where
  wrapping might pay.
- The ledgers traced up and down, so the claim graph is extended and
  connected.

## Success criteria

- Each unit's findings are in the page its brief names, for a reader who was
  not here; every runnable result is rerun by one script.
- No unit edits another's files.

## Waves

Wave 1, in parallel:

- [x] <https:followups.kb/2026-12-09-001-the-policy-modelled-in-lean.md>
- [x] <https:followups.kb/2026-12-09-002-a-monitor-as-no-op-and-as-machine.md>
- [x] <https:followups.kb/2026-12-09-003-the-parked-python-probes-kept-in-step.md>
- [x] <https:followups.kb/2026-12-09-004-kids-finance-under-a-change-of-operations.md>
- [x] <https:followups.kb/2026-12-09-005-the-ledgers-traced-up-and-down.md>

Done: the five units' records are in git from `a1d3014` to `43ddb43` and the
commit after (`git log -- layering/followups.kb/`).

Wave 2, the coordinator's own: the ledgers amended from units 001, 002 and
004, after 005 has landed; what needs the owner, presented.
