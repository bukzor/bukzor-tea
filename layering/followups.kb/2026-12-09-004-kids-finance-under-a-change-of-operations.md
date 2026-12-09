---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - layering/followups.kb/CLAUDE.md
  - layering/policy.md
  - layering/kids-finance.md
  - layering/kids-finance.d/check.sh
---

# Kids' finance under a change to a type's operations

**Parent:** <https:../followups.md> (wave 1)

## Problem Statement

Kids' finance was lowered into Python in two variants: `pass`, where `iou`
and `store` pass `money`'s Amount on, and `wrap`, where they give opaque
types of their own. Its change event, a move to Japan, changed Amount's
representation, and wrapping contained nothing: both variants took the same
repair (`layering/kids-finance.md`). The page names the one event that might
come out differently and leaves it unmeasured: a change to Amount's
*operations*. That is the last untested part of the policy's working answer
on when a layer should hide a lower type (INTERPRET, PASS_OR_WRAP, EXIT).
Measure it. The reader is the owner, weighing whether wrapping ever pays.

The event: the family now holds two currencies at once (a grandparent sends
dollars to a household in yen, or the like; keep it something a
seven-year-old follows). An Amount gains a currency, and adding or comparing
across currencies must fail. Start from the `before` tree of each variant.

Run it in both variants, as the first event was run, keeping the new trees
beside the old so the diffs rerun. For each: the checker's errors once
`money` alone has changed, the files and lines the repair touched, and which
layers' source was untouched. Then say plainly whether wrapping paid, by how
much against its up-front cost, and why: in particular whether the ways back
to `money`'s Amount (`in_money()`) carried the change through the wrappers.

Add the result to `layering/kids-finance.md` so the page says what holds now
for both events, findings first, and extend `check.sh` to rerun it.

While there: the page and the trees name each layer's test dependency group
`test`; the policy writes a test group `tests` (PLURAL: a plural names a
collection of what is named in the singular, and the group holds tests).
Rename the group across the trees and the page, and keep `check.sh` green.

**Scope (only these files):** `layering/kids-finance.md`,
`layering/kids-finance.d/`, this file.

## Steps

## Decisions

## Open Questions

## Final report
