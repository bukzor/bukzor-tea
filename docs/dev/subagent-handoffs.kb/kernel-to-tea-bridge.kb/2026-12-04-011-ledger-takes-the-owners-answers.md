---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/unruled.kb/01-read-the-spec.md # "Answered in chat, 2026-12-04" to the end
  - docs/dev/unruled.kb/03-canvas-help-overlay.md
  - docs/dev/claims.kb/generalized-mvc.md # whole: you edit it
---

# The ledger: the owner's answers of 2026-12-04, filed

**Parent:** [the bridge plan][plan] (wave 4)

## Problem Statement

The ledger, `docs/dev/claims.kb/generalized-mvc.md`, is the one home of the
owner's goals and of the design. On 2026-12-04 the owner answered the review
question in chat, and a session took the answers down in unruled 01: two quoted
blocks of rulings, then an agent's draft of three open claims the ledger lacks.
None of it is in the ledger yet. File it, so that an agent reading only the
ledger works from what the owner now wants.

The ledger has one writer, the coordinator, and in this unit you write it on
the coordinator's behalf: the rule against editing the ledger in this
directory's `CLAUDE.md` does not bind you here. Load `Skill(llm-claims)` before
you edit, and follow its bank for changing and signing claims.

What filing means, claim by claim:

- A ruling is the owner's, signed `!`, at the scope they stated: every
  qualifier in the quoted block survives. Where it amends a claim the ledger
  already holds (TEA_FIRST is tentative and good enough, not a requirement;
  "additionally" meant beside counter-plus-HTTP, which is therefore owed;
  whole numbers bind traces and conformance only), amend that claim in place.
  The owner has ruled that the ledger's writer may reword a `!` claim to match
  what they now mean. Where it is new (the three goals and the order they
  close in; the rulings on reading `python/canvas.py`), add a claim where its
  subject already lives.
- A claim the ruling contradicts or leaves hanging is revised, or retracted,
  with its dependents swept.
- The three open claims the draft lists become `?` claims, each saying what
  would close it. Check the draft's statement that the ledger already holds
  the other nine open, and fix any that is not.
- unruled 03 is answered by the second block ("one boolean is not
  convincing"). Once that answer is in the ledger, `git rm` the file.

Leave unruled 01 as it is: another unit is reading it, and the coordinator
trims it when the wave closes. Do not add a claim for something only an agent
said. If a ruling could be read two ways and the readings would be filed
differently, file the narrower and name the other in Open Questions.

**Checks:** every sentence of the two quoted blocks is traceable to a claim,
listed label by label in the Final report; `grep -nE '[A-Z_](\?[+!]?|[+!])( |:)'`
over your diff shows no claim left with a mark its text does not earn.

**Scope (only these files):** `docs/dev/claims.kb/generalized-mvc.md`,
`docs/dev/unruled.kb/03-canvas-help-overlay.md` (to remove), and this file's
sections below.

## Steps

- [x] File the first block (goals, TEA_FIRST, whole numbers, clock, the
      second demo, the gaps) and sweep its dependents.
- [x] File the second block (reading `python/canvas.py`); `git rm` unruled 03.
- [x] The three open claims; check the other nine.
- [x] Checks, quality passes, commit.

## Decisions

- Where a later owner ruling of 2026-12-04 (a `[!TODO]` callout in
  `spec/README.md`, commit a0d722d, after unruled 01's blocks) sharpens a block
  ruling, the ledger files the later one: `init` is given the level-input
  (INIT_READS_WORLD, and SHAPE's init-fn now takes it); a binding types each
  kind of message (CHECKED_MEMBERS). Reason: the ledger must say what the
  owner now wants.
- The same applies to "the spec owes a sentence on why keys need no
  subscription". The later callout says the opposite: no adapter is wired
  that the program did not ask for, the key adapter included. SOURCES_NAMED
  files the later one, and the earlier sentence is not filed.
- TEA_FIRST is `?!`: the ledger's header ruling marks temporary stipulations
  `?+` or `?!`, and "tentative" is temporary. It closes when the owner confirms
  or replaces it.
- The draft said the ledger held nine gaps open. Eight were `?`. V0_BUILT is a
  certified fact, so its unbuilt groups and C pump had no open mark. V0_PLAN
  now carries `(todo)`. GAPS_LATER lists all twelve.

## Open Questions

- KEYMAP_IN_PROGRAM and PAUSE_PART are filed for the canvas only. Do they
  generalize? If they do, MVC_SPLIT drops the option of decoding raw input
  in the runtime, and the other reading would be filed as a rule for every
  program.
- MACHINE_REGISTERED: is a part that holds state and is wired by hand inside
  one program a machine? MACHINE+ reads as yes. The ruling, read narrowly,
  reads as no unless the part is registered.

## Final report

Checks: the brief's mark grep over `git diff aa70464` lists 16 new or changed
claim lines. Each mark is earned: `!` records a ruling, `?` names what would
close it, `+ (todo)` is a plan not yet built. Every `<-` on them names a
defined label, and none forms a ring.

Each sentence of the two blocks traced to its claim:

- Block 1: three goals in order, and the demo as evidence: GOAL_ORDER.
  Tentative: TEA_FIRST. Whole numbers: WHOLE_NUMBERS and PROGRAM_FRACTIONS.
  Clock: CLOCK_LEVEL_INPUT. "Additionally", overfitting and counter-plus-HTTP
  owed: ACCEPTANCE, V0_BUILT, V0_PLAN `(todo)`. Open claims for later:
  GAPS_LATER, EDGE_LEVEL_FIT, OVERFIT, SLICE_COVERAGE.
- Block 2: keymap, help lines and the one boolean: KEYMAP_IN_PROGRAM. Pausing
  and parts wired by hand: PAUSE_PART. `init`: INIT_READS_WORLD and SHAPE.
  `subscriptions`: SOURCES_NAMED. Strings and dicts: CHECKED_MEMBERS. A
  stateless part, registration and annotation: MACHINE_REGISTERED.

Unruled 03 is removed. Unruled 01 is unchanged. Commits: 0ec70d2, 1223a84, and
this file.

Simplify: once its gaps are claims here, unruled 01's agent draft can be cut.
The spec's `[!TODO]` callouts now repeat INIT_READS_WORLD, SOURCES_NAMED and
CHECKED_MEMBERS. Each callout can shrink to a pointer at its claim once it is
burned down.

[plan]: ../kernel-to-tea-bridge.md
