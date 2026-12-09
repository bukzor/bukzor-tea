---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read the conventions, the claims skill's passes, and the three ledgers
      whole; counted claims by mark and mapped every label cited elsewhere
- [x] Arrows: every premise a claim leans on, named (no mark changes)
- [x] Marks: each `+` its premises settle goes bare
- [x] Duplicates and stale lines: one home each
- [x] UNCLAIMED and HAIRBALL traced
- [x] Questions the trace raised, added
- [x] Walk again over what changed; sweep; final report

## Decisions

- No label renamed; 102 of the 142 are cited in other files.
- In `benefits.md` an arrow is entailment, so UNCLAIMED, which is no benefit,
  cites in its text and has no arrows; a precondition of a benefit
  (CONTAINED's EXIT, DETERMINED's CALLABLE) goes in text or a `//` note.
- A `!` got arrows only, never new text or a new mark.

## Open Questions

- For the owner: GOAL! against SIZE+ and WITHIN+ (HAIRBALL); PLATFORM! and
  STDLIB! say "tentatively" but are `!`, where TENTATIVE has `?!`; SPAN+
  against OWN_TYPES! (OWN_NAMES, now with the consequence stated).
- For the coordinator: `python-tea.md` row 8 cites UNCLAIMED for "no benefit
  rests on NAMESPACE", now BY_NAME's; TEST_DEPS is `(todo)` until kids'
  finance's checker inherits (unit 004's files); unit 001 models the
  benefits as they were, without RECUT, BY_NAME, ROLES_READ.

## Final report

Claims by mark, before and after (policy, python-claims, benefits together):
`!` 42 to 42; `+` 29 to 23; `?` 13 to 13; `?!` 6 to 6; `?+` 16 to 20; bare
36 to 42; 142 to 146 claims. Graph (`trash/layering-005/graph.py`): no dangling
arrow, no cycle; 78 arrows more; claims with no arrow in or out, 31 to 7 (three
theories, LISTED, LEAN, PARKED, UNCLAIMED).

Marks changed. `+` to bare, each on the arrows its premises now name:
SUPPORT_TESTED (MOVE_OR_MAKE_PLAIN already makes the test owed, not a
condition), NOT_SHIPPED (test support's definition, EDGE_USED, TEST_ROOT),
HIDING_SPLIT (ROLE_PER_INVARIANT, NEUTRAL, CHEAP, FRICTION), OWN_TYPES_CHECK
(CONFORMANCE), TYPING_PACKAGE (DECLARED_ONCE), ENFORCED (BEARS).
UNCLAIMED `?` to `?+`: it now holds an answer.

Added: RECUT, BY_NAME, ROLES_READ (benefits of SPAN, NAMESPACE, ALIAS);
WORLD_SIDE? (is `bkz.world.X` a layer: ONLY_LAYERS, MAY_NAME and ROOT say no,
REFERENCE and COMPOSED treat it as one). Folded: TEST_ROOT's last clause, which
was TESTED_BELOW. Restated: ONE_FACE and WIRING rest on OWN_TYPES; CONTAINED
stops only without an exit; TEST_DEPS follows TEST_INHERITS; OWN_NAMES,
HAIRBALL (no tangle crosses a layer; inside one, a way out and no bar),
UNCLAIMED (NESTING and PLATFORM bear nothing of their own). None split.

Left: `+` choices that decline an alternative (SPAN, WITHIN, SIZE,
WORLD_TESTS, MAY_NAME, HANDED_IN, DECLARED_ONCE), unsupported rules
(ROLE_PER_INVARIANT, AUTHORITY), REFERENCE+ (a term), PURE_EACH+ (its prelude
list); STRICTIFY!'s edge clause, which follows from OWN_TYPES but is a `!`;
PYTHON_CAN's unsupported "weakest of the four hosts"; PRELUDE!'s
"unenforceable in practice", which evidence would settle. Would simplify:
READS_TRUE! split into its edge and facade halves, cited one at a time.
