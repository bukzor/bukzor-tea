---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read the brief, its required reading, and every claim naming a level-input
- [x] IO: READINGS and INIT_AT_STARTED added; EDGE_LEVEL, SHAPE, SOURCE_PORTS,
      EDGE_LEVEL_FIT revised; LEVEL_INPUT_ENCODING struck
- [x] COMPOSE (LOCKSTEP), MAPPINGS, TEA_RELATION
- [x] CONTRACT, KERNEL_RELATION (EDGE_AS_OPTION), PROOFS, head note
- [x] Checks; commit the ledger (caed2a5) and this file

## Decisions

- Struck, not revised in place, where the label names a level-input and
  another file cites it (LEVEL_INPUT_ENCODING, D4_IS_LEVEL_INPUT, cited by
  `python/.claude/todo.kb/2026-12-06-000-...`): a live claim named for what it
  denies misleads, and the struck line still answers that file's grep. Their
  content went to READINGS, a new claim under LEVEL_DROPPED.
- ATOMIC_LEVEL_INPUT deleted: no subject left, and READINGS says how a reading
  stays with its event. TEA_GAP renamed TEA_INPUTS (cited nowhere else).
- INIT_READS_WORLD! now holds only the owner's sentence, sensatim from
  `unruled.kb/01-read-the-spec.md` at 2a8c954; the agent's mechanism rides as
  INIT_AT_STARTED+ (ruling fidelity). Its `(todo)` is off: `Started` and
  readings before it are built, though no test holds `Sampled(Time, at=Started)`.
- BASIS_FIT left as it was: it names no level-input, and its Moore argument is
  about edge-outputs. A view of state alone makes level-outputs Moore-like,
  which strengthens it.
- LEDGER_FOLLOWS and the head note now say a claim the owner's ruling settles is
  revised at once; without that, this sweep contradicts them.
- REPLAY_TRACE's tuple loses its level-input and is "one per edge-input"; its
  `// re-evaluate` note on monitors stays (traces are out of scope).

## Open Questions

- DOMAIN_MODELING?+, MAP_SHADER, MAP_BEAM: shaders as a machine stepped per
  frame with uniforms in state, and ETS reads as readings, are tentative. A
  shader (or BEAM process) written as a machine closes each. SHADERS?+'s
  "feasible" now rests on that.
- Whether the kernel holds a program with its `Sampled` machines (the owner,
  034: "the state is fully in the program, if you include any/all subscription
  machines") is unstated in the ledger; EDGE_AS_OPTION says only that sampling
  adds no port. The Lean's port of the Python would settle it.

## Final report

Checks, on caed2a5: `grep -n 'level-input'` gives LEVEL_DROPPED (177) and
LEVEL_OUTPUT_NAME (190), struck LEVEL_INPUT_ENCODING (297, 299),
D4_IS_LEVEL_INPUT (480) and CLOCK_LEVEL_INPUT (483), and CHECKED_MEMBERS (613),
an owner's `!` that keeps one clause saying its level-input half went with
LEVEL_DROPPED. A script over every `<-` (121): each names a defined label or an
import, and none of a live claim names a struck one. The mark grep over the
diff shows IO+, READINGS+, INIT_READS_WORLD!, INIT_AT_STARTED+, EDGE_LEVEL+,
EDGE_LEVEL_FIT?, DOMAIN_MODELING?+, TEA_INPUTS?+, CHECKED_MEMBERS!; each earns
it. TRACE_SIZE went from `+` to bare: it now follows from REPLAY_TRACE and
READINGS. `!` text changed: INIT_READS_WORLD (agent's mechanism moved out) and
CHECKED_MEMBERS (level-input clause). No `// re-evaluate` note on another
subject was touched.

Would simplify: the `!` claims still carry agent text beyond the owner's words
(CHECKED_MEMBERS's second sentence); splitting them as INIT_READS_WORLD now is
would make every `!` sensatim.

[plan]: ../kernel-to-tea-bridge.md
