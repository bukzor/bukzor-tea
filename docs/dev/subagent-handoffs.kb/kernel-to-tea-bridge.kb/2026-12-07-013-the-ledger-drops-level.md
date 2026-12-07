---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/claims.kb/generalized-mvc.md # whole: you edit it. Its head note first, then LEVEL_DROPPED and what is under it
  - spec/README.md # the design the Python holds today: "Events and sources", "Mealy machines and subscriptions", "A program"
  - python/tea/sampling.py # `Sampled`, as the Python defines it
  - python/.claude/rationalize.md # "The owner's rulings, 2026-12-06": their words on the time, on edge configuration, on sampling
  - python/.claude/postbox/from/python-formalized-for-tea/034-four-statements-of-the-owner.md # four more of the owner's statements, quoted
---

# The ledger: "level" is dropped, and every claim that named a level-input follows

**Parent:** [the bridge plan][plan]

## Problem Statement

On 2026-12-07 the owner ruled, to the coordinator: "yes, it seems like we're
dropping 'level' as a concept. we've generalized the same idea in our Sampled
subscriptions, which the core tea system need not know about". The ledger
holds that as LEVEL_DROPPED. Beneath it are SAMPLED_OUTSIDE_CORE, a checked
fact, and LEVEL_OUTPUT_NAME, what the ruling leaves open. CLOCK_LEVEL_INPUT,
which it reverses, is struck. Nothing else has followed: about thirty lines of
the ledger still name a level-input (`grep -n 'level-input'`), and several of
its `// re-evaluate` notes exist only because that question was unruled.

Sweep the ledger for this one ruling, so that an agent reading only the ledger
learns that a machine's inputs are events, and how a value that is always
current now reaches a program. The ledger is the one home of the owner's goals
and of the design, and every agent briefed in this repo is told to read it, so
a claim left stating the old shape is worked from.

The ledger has one writer, the coordinator, and in this unit you write it on
the coordinator's behalf: the rule against editing the ledger in this
directory's `CLAUDE.md` does not bind you here. Load `Skill(llm-claims)` before
you edit, and follow its bank for changing, signing and retracting claims.

What sweeping means, claim by claim:

- A claim that names a level-input, or rests on one, is revised in place to
  what holds now, in the present tense, with no account of what it used to
  say. Its `// re-evaluate` note goes once the claim no longer needs one.
- A claim that goes away with nothing in its place is deleted, unless a reader
  still has a use for knowing what was declined. Then strike its label
  (`~~LABEL~~`), say in one clause what replaced it, and keep the reasoning a
  reader would otherwise repeat. The owner's rule of 2026-12-04: deletion is
  for where the reader has no use for knowing.
- A `!` claim keeps the owner's sense and their words. Where LEVEL_DROPPED
  reverses one, say so and cite it, as CLOCK_LEVEL_INPUT does. Where it changes
  only the mechanism, keep the owner's sentence and restate the mechanism:
  INIT_READS_WORLD's "`init` should not have to guess" still stands, and how
  `init` asks has changed.
- The mechanism's home is the spec. A claim states the commitment (what is
  true of every program, and why it beat the alternative) and names the spec
  section. It does not restate how `Sampled` works: the Python is still being
  reshaped, and a restated mechanism goes stale.
- Leave alone the word "level-output" and every claim about one
  (RECONCILIATION and the rest), since LEVEL_OUTPUT_NAME is open. Leave alone
  every `// re-evaluate` note about something else: events and replies,
  routes, traces, composition, the failure policy. Those wait for the Python
  to settle (LEDGER_FOLLOWS).
- Sign nothing as the owner's except their quoted words, with the date and the
  session that heard them. What you decide is `+`, or `?` where evidence or
  the owner would settle it.
- Do not rename a label that another file cites. Before renaming one, run
  `git grep -n -w LABEL -- . ':!docs/dev/claims.kb/generalized-mvc.md'`.

Read the claims under KERNEL_RELATION, and the MAP_ claims, with care. Several
say how a level-input shows in the kernel or in a domain: EDGE_AS_OPTION,
BASIS_FIT, and MAP_SHADER's "the level-only special case", on which SHADERS
rests. Where the right revision turns on what the Lean will hold, or on a
domain nobody has built, do not guess. Mark the claim open, say what would
close it, and list it in Open Questions.

**Checks:** `grep -n 'level-input' docs/dev/claims.kb/generalized-mvc.md` lists
only LEVEL_DROPPED's family, struck claims, and lines you name in the Final
report with the reason each stays. Every `<-` names a label the file defines
(the `KERNEL_` labels and TEA_PROGRAM are imported). No claim rests on a struck
or deleted one. `grep -nE '[A-Z_](\?[+!]?|[+!])( |:)'` over your diff shows no
claim with a mark its text does not earn.

**Scope (only these files):** `docs/dev/claims.kb/generalized-mvc.md`, and this
file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
