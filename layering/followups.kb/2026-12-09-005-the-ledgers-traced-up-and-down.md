---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - layering/followups.kb/CLAUDE.md
  - /home/bukzor/.claude/skills/llm-claims/SKILL.md
  - /home/bukzor/.claude/skills/llm-claims/skill.kb/quality-passes.md
  - /home/bukzor/.claude/skills/llm-claims/skill.kb/quality-passes.kb/
  - /home/bukzor/.claude/skills/llm-claims/skill.kb/must-read.kb/before/
  - layering/policy.md
  - layering/python-claims.md
  - layering/benefits.md
---

# The ledgers traced up and down

**Parent:** <https:../followups.md> (wave 1)

## Problem Statement

The layering policy is three claim ledgers: `layering/policy.md`, its
lowering `layering/python-claims.md`, and `layering/benefits.md`. They grew
fast over two days of rulings, and their claim graph is thinner than what
the claims know of each other. The owner asks for a trace up and down, and
means by it (their words, "notionally, not literally"):

> - trace up: look at each claim. does it have support that's implied or
>   otherwise easily stated but currently unstated?
> - trace down: are there claims that are derivable, unstated, but "worth
>   stating"? We have a good policy for writing derivable claims somewhere
> - could a split (or fold) of claims allow them to better share support?
> - do we have duplicate claims (perhaps with minor rewording)?
>
> note that the overall effect of these is to extend and connect the claim
> graph.

The claims skill's quality passes are the method: smoothing is the walk up
and down, and corollaries, stated choices, standing honesty and graph health
are what it asks at each claim. Read them all first, and the whole of the
three ledgers before changing any of it. For this unit only, those three
ledgers are your scope, though the conventions file reserves them to the
coordinator.

The owner's standing wishes that bear on it:

- **Fewer stipulated claims.** "add support if it's missing. if it's not
  missing, the + is unwarranted." A `+` that its premises settle goes bare
  with the arrows named. A `+` or `!` that evidence would settle is a held
  question (`?+`, `?!`) and names what would close it. This is tertiary in
  priority and important.
- **A consequence is listed where its derivation takes work a reader is
  unlikely to do readily** (the policy's LISTED): the test for "worth
  stating". The policy's own PLURAL, TENTATIVE, FRICTION and READS_TRUE are
  premises many claims lean on without citing.
- **Retcon over scarring**: a claim says what holds now.
- **Quotation sensatim and amendment by retcon are standard** for a `!`: you
  may restate a ruling to fit its neighbours, keeping the owner's sense. You
  may not change what a ruling rules, widen or narrow its scope, or turn a
  `!` into anything else. Where a `!` seems wrong or two seem to conflict,
  leave both and report it.

Particular debts to settle on the way, from `benefits.md`:

- UNCLAIMED: SPAN, NAMESPACE, NESTING, ALIAS, PLATFORM and OWN_TYPES are
  rules no benefit names. Trace each up: which benefit or goal does it bear?
  State the benefit if there is one and it is missing; say so plainly if you
  find none.
- HAIRBALL: the goal's "a ball of hair can't form, by construction" has no
  statement that survives one fat layer being legal (SIZE, WITHIN, CHEAP).
  Trace it and say what the ledgers can and can't claim.
- The policy says "test support" in prose and writes its group `[testing]`;
  the name is before the owner. Leave it.

Keep every label that another file cites (`grep -rn LABEL layering/ python/`
before renaming one), or fix every citation in `layering/`; a citation under
`python/` is not yours, so keep that label.

Report, in your Final report, for the owner: the count of claims by mark
before and after; each claim whose mark changed and why, in a line; each
claim added, folded, split or removed; and what you looked at and chose to
leave. Commit in steps small enough to review, one kind of change each.

**Scope (only these files):** `layering/policy.md`,
`layering/python-claims.md`, `layering/benefits.md`, this file.

## Steps

## Decisions

## Open Questions

## Final report
