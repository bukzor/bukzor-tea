---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
