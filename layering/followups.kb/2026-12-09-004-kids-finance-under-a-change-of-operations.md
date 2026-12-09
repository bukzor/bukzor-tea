---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Rename each layer's `test` group to `tests`, trees, `layers.py`, `check.sh`, page; rename the `after` trees `japan`
- [x] Write money's two-currency Amount; run the checker on each variant with money alone changed
- [x] Repair each variant (`pass/two-currencies`, `wrap/two-currencies`); measure
- [x] Extend `check.sh`; add the findings to `kids-finance.md`

## Decisions

- **The household stays on dollars; Grandma sends a ¥1000 bill.** The brief
  says to start from `before`, which is in dollars.
- **The currency is a run-time field, and it has no default.** A type-level
  currency (`Amount[USD]`) would make the change one the checker sees, and
  BETWEEN_VALUES puts an invariant between two values at run time. Without a
  default, no amount is quietly in dollars, and every construction is
  reported.
- **Equality across currencies is `False`; only arithmetic and ordering
  fail.** $5 and ¥5 are not equal, and saying so is no error.
- **`ZERO` becomes `zero(currency)`, and money gains a `Purse`** (Beck's
  MoneyBag) for holdings in several currencies. The child's worth returns
  one. Owning it in money keeps each layer above from inventing its own.
- **The `after` trees are renamed `japan`**, so two events sit side by side.
- **`across-currencies.py` stands outside the trees** and is not type
  checked: it imports one tree's child against another tree's money, which no
  single checker config describes.

## Open Questions

- The trees repeat each layer's edges in its `tests` group, against
  TEST_INHERITS. Out of this brief; one more mechanical pass would align them.

## Final report

`check.sh` is green: every tree's tests pass and type-check clean (six
trees), the negative check reports its 13 errors, and both events' measures
print. Findings live in [the page][page], "The second event: two currencies
at once" and the table under "Measured costs".

Result: wrapping did not pay. The cost up front was 45 lines. The second event
cost the same in both variants: 18 checker errors (19 when wrapped), the same
seven files, and the same −29 +115 lines. The `in_money()` exits, and the
wrappers' forwarded operations, carried the change straight through. The child's
worth broke at run time, and the checker could not see it. Only interpreting the
amount would have contained the change.

Deviations: the `after` trees were renamed, and the page's two gaps that the
policy now answers (EXIT, TEST_INHERITS) were taken out of its gap list.

Would remove or simplify: the trees' repeated test-group lists
(TEST_INHERITS). Also `check.sh`'s scratch path still says `layering-003`.

[page]: ../kids-finance.md
