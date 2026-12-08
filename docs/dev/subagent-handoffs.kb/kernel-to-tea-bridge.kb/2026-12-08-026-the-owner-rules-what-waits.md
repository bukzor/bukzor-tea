---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/unruled.kb/ # both files: your subject. The coordinator wrote them, and "My position" in each is the coordinator's
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md # "Success criteria": the third is question 01
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-024-typescript-follows-the-python.md # the coordinator's three reviews: what was checked of the page, and what was not
  - typescript/page/README.md # written for the owner, beside their `keys.ts`
  - spec/README.md # "The wire", for 02: the owner's ruling so far, and its `[!TODO]`
  - python/.claude/rationalize.kb/2026-12-08-064-one-equality-and-sources-as-values.md # the probe that 02 rests on
---

# The owner rules what waits for them, with you

**Parent:** [the bridge plan][plan]

## Problem Statement

For a new session, `unruled-aide`. You work with the owner, live, in this
window. They asked for you: "spawn a session to help me with the unruled".

`docs/dev/unruled.kb/` holds what waits for the owner's ruling: two questions
today. Everything the bridge plan set out to build is built, and the plan
closes on the first of them. The goal is that the owner rules each, having
seen for themself what it turns on. Their measure, of all this work:
"formalism is rigorous and simple, implementation is useful and usable."

**Your role differs from the coordinator's, on purpose.** The coordinator
wrote both questions and argues a position in each. A second agent that reads
the same sources the same way agrees out of shared bias, and the owner's rule
for that is "two usefully-differing roles, such that agreement is more likely
to be due to truth than bias". So you are the owner's aide, and no position's
advocate:

- Before the owner relies on a sentence of a question file, check it against
  the tree: run the check, read the code, rerun the probe. Say what you
  checked and what you could not.
- Make the strongest case against the coordinator's position in each, to the
  owner, from what you find. Where you end by agreeing, say what you tested to
  get there.
- A question the files should ask and do not is a finding. So is a third
  answer: 02 names one that nobody has probed.

**The owner's first look at the page is theirs.** They have not run it, and a
first look cannot be had twice. Start the page when they ask (`pnpm page`,
from `typescript/`), let them press the keys, and take what they say as the
evidence. Do not tell them beforehand what they will see or what to conclude.
The same holds for their first read of the page's README.

**Only what the owner wants or meant waits for them.** The owner, 2026-12-07:
"vetos are not, by default, items 'waiting for you'." An agent's choice that
stands unless vetoed is no question for them. If they ask what else is open,
sweep with `Skill(review-open-questions)`. The ledger's LEVEL_OUTPUT_NAME is
the one open question of theirs known to have no file here.

**What you write.** `docs/dev/unruled.kb/` is yours while this unit is open
(the licenses table in `/CLAUDE.md` has your row): the owner's answer under
"Your answer:", in their words, quoted and dated; a question file mended
where it is wrong or has gone stale; a new file for a question of the
owner's that has no home. What follows from a ruling is another's to do:
the coordinator files it in the ledger and closes the plan,
`python-rationalize` lands 02's in the spec, and `typescript-port` mends the
page. So point the coordinator at each answer as it lands, with a message to
`generalized-mvc-boss`.

The owner's clone of their app is beside this repository ([`keys.ts`][keys]):
read it, and write nothing there.

**Checks:** `llm.kb-validate docs/dev` passes.

**Scope (only these files):** `docs/dev/unruled.kb/`; this file's sections
below; scratch in `/trash/bridge-026/`.

## Steps

- [x] Read the brief and its required reading, at `c3f854b`.
- [x] Checked 02 against the tree: probe 064's hard cases rerun on a clean
      export of `c3f854b` (`/trash/bridge-026/head/`). Both silent faults
      stand; the two class-on-wire cases fail, as `3cab9bb` mended them.
- [x] 01: the owner looked at the page first, then ruled, with the case
      against before them (their milestone 0.4 among it): "yes".
- [x] 02: ruled. A ratio was never in question; a float may be carried, so
      probe 064's equality, which refuses one, is out.
- [x] 03, new, for the ledger's LEVEL_OUTPUT_NAME: ruled, level and edge go.

## Decisions

- 02's case against, as the aide gave it: the file fused two choices. The
  TypeScript core's `equal` tells `true` from `1` and admits `1.25`, so
  righting `==` does not need floats refused.

## Open Questions

- 02: does the 2026-12-04 ruling, whole numbers only in traces, still stand?
  If so a run that carries a float cannot be traced, and rounding does not
  change that: a rounded float is still a float, which the wire refuses.
  The ledger's FLOAT_IN_TRACE. Answered:

  > [!@bukzor] 2026-12-08, asked whether a trace should be able to hold a
  > float: "able to: yes. wise: no." and "see above for more words", that is,
  > their ruling on 02: "for reproducibility, comparability, recommend
  > rounding to a precision lower than the actual support."

  The aide first read this as a work order: the wire owes a written form for
  a float. The owner corrected it, 2026-12-08: "that's a different ruling,
  about what we will do, here / you asked about what should be possible,
  rather". So the ruling is what the design must permit: nothing in it may
  forbid a float in a trace. Whether a float's written form is built here is
  not ruled, and nothing is owed.

## Final report

Nothing waits for the owner. They ruled 01, 02 and 03 in the files, and
FLOAT_IN_TRACE above; each was pointed to the coordinator as it landed, and
the first three are filed at `1fef50d`. `llm.kb-validate docs/dev` passes.

Checked against the tree: 02's two faults, rerun at `c3f854b`; the TypeScript
core's `equal`; the wire's refusal of `Fraction` and `1.25`, and its writing
of a dataclass ratio. Not checked: the Lean's equality, and 01's 1800 traces.

Deviation: 01's verdict was taken after the case against, not before it, so
the owner ruled with their milestone 0.4 in view.

To remove: the three files in `docs/dev/unruled.kb/`, once the TypeScript's
links to 01 and 02 are gone (the coordinator's); `/trash/bridge-026/`.

[plan]: ../kernel-to-tea-bridge.md
[keys]: ../../../../../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/keys.ts
