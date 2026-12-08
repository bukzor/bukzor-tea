---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/claims.kb/generalized-mvc.md # whole: the file you change. LEVEL_DROPPED and LEVEL_OUTPUT_NAME are the two rulings
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-025-the-ledger-follows-the-python.md # the pass before this one: its rules for names, pointers and the owner's words hold here
  - docs/dev/formalization.md # the words that stand: how the account says what the ledger says with "level" and "edge"
  - docs/dev/formalization.kb/CLAUDE.md # how the account is read
  - spec/README.md # "Events and sources": the words a reader of the spec has
  - python/docs/dev/claims.kb/design.md # the Python's own ledger, for a reason the ledger would otherwise state again
---

# The ledger drops "level" and "edge"

**Parent:** [the bridge plan][plan]

## Problem Statement

The owner, 2026-12-08, asked whether the design's ledger keeps "level" for
outputs: "we should remove the obsolete terminology: level (and its converse:
edge)" (the ledger's LEVEL_OUTPUT_NAME). Their earlier ruling, LEVEL_DROPPED,
dropped the level-input. The Python, the spec and the formal account already
say neither word. The ledger, `docs/dev/claims.kb/generalized-mvc.md`, says
them in some 120 lines, mostly from COMPOSE to CONTRACT, where it holds the
design's reach past what is built "in its own words: edge, level and port"
(its head note). This unit restates those.

Load `Skill(llm-claims)` first.

The terminology is removed, and not renamed: a new pair of coined words in
place of the old pair would keep it. Say each claim in the words the spec and
the account have for the thing: an event, and what a call caused; a source, a
subscription that takes each event of it or samples it, a reading; a view and
the subscriptions, which a call's output holds. Where a claim says nothing
once the words go, it is struck, or cut to a pointer if another file states
what is left of it. Where the ledger reaches past what is built and no file
has a word, describe the thing plainly, at the length that takes.

What stays as written:

- the owner's quoted words, and a struck claim;
- a published system's or a domain's own term (an edge-triggered interrupt,
  a game's level, "top-level"): list each you keep, with why;
- LEVEL_DROPPED and LEVEL_OUTPUT_NAME, the labels of the two rulings.
  LEVEL_OUTPUT_NAME loses its `(todo)` when the pass is done, and says so.

A label that carries LEVEL or EDGE (EDGE_LEVEL, EDGE_AS_OPTION,
EDGE_OUTPUT_ORDER, VIEW_IS_LEVEL_OUTPUT, LEVEL_IDENTITY and the rest) is
renamed for what its claim now says, with every `<-` and every citation
following it; a struck claim keeps its label. Before renaming one,
`git grep -w` it outside the ledger: where another agent's file cites it, list
that file for the coordinator, and rename anyway. "Port" is not ruled on: keep
it where it still says something the other words do not, and say in Decisions
what you found.

The same words are in
`/.claude/ideas.kb/2026-12-04-000-what-the-remaining-domains-need-built.md`,
which the todo list points at: restate them there by the same rules.

Do not settle a goal of the owner's by inference. A `!` claim whose sense
would change with its words is a finding: restate it as closely as the words
allow, and list it for the coordinator with both readings.

Commit the renames apart from the restating, so each diff reads alone. Your
record holds a table of every claim struck, cut to a pointer, renamed, or
changed in what it says (not each one reworded): its old label, its new one,
which of the four, and where the fact now lives. The coordinator reviews the
diff by it.

**Checks:** `git grep -n -w -i -E 'levels?|edges?'` on the two files finds
only what "What stays as written" allows, each line listed in your record;
every label after a `<-` is defined once; `python3 -I trash/bridge-025/check.py`
is as clean as it is now (copy and extend it in `/trash/bridge-027/` if you
need); `llm.kb-validate docs/dev .claude` passes. Say the ledger's line count
before and after.

**Scope (only these files):** `docs/dev/claims.kb/generalized-mvc.md`;
`.claude/ideas.kb/2026-12-04-000-what-the-remaining-domains-need-built.md`;
this file's sections below; scratch in `/trash/bridge-027/`.

## Steps

- [x] 0. Reflowed, no word changed · 1. Six labels renamed (`2794bcc`) · 2. The
      ledger restated, in four commits · 3. The ideas file · 4. The checks

## Decisions

- What stands in: an edge-input is a message (an event, as the world gives it),
  an edge-output a cause, a level-output a view: any view-fn's value, the
  subscriptions among them, as SHAPE and SUBS_ARE_A_VIEW said already.
- CONCERN_LEVEL keeps its label: its claim is the owner's quote, unchanged, and
  "level" there is a layer of abstraction. Nothing outside the ledger cites it.
- "Port" is kept where it means one input or output by name, whatever its kind
  (NAMED_PORTS, OFFERS, DATA_PORTS, ROUTE, EVENT_AS_OPTION and seven more), as
  IO's headline now says; it went from DELIVERY, DELIVERY_FIT, SHAPE, MAPPINGS.
- Reworded, to keep the list of what stays short: "pin levels", "built on edges
  alone", "term-level theorems" (BASIS_SEMANTIC_LAYER!), all ordinary English.
  RECONCILE gains one clause: the Python's reconciling is the account's CHANGES.
- No `!` changed sense. Reworded: SOURCES_NAMED ("edge-inputs" to "messages"),
  CHECKED_MEMBERS and LEVEL_DROPPED (prose beside the quote), GAPS_LATER (a label).

| Old label | New label | Which | Where the fact lives |
| --- | --- | --- | --- |
| EDGE_LEVEL+ | DELIVERY+ | renamed | here: once and in order, or a current value |
| EDGE_LEVEL_FIT? | DELIVERY_FIT? | renamed | here; GAPS_LATER cites it |
| VIEW_IS_LEVEL_OUTPUT | SUBS_ARE_A_VIEW | renamed | here |
| LEVEL_IDENTITY+ | RECONCILE_IDENTITY+ | renamed | here |
| EDGE_OUTPUT_ORDER+ | CAUSE_ORDER+ | renamed | here; the account's PERFORMED |
| EDGE_AS_OPTION | EVENT_AS_OPTION | renamed | here |
| IO+ | the same | changed | it said what DELIVERY says; now what a machine takes and gives, and what a port is. Ontology: port, view-fn, reading |
| MAPPINGS | the same | changed | headline: events, readings, causes, views, where it had "the three port kinds" |
| LEVEL_OUTPUT_NAME! | the same | changed | `(todo)` off; says it is done, and where the words stay |

None struck, none cut to a pointer: each claim still says what it said.

## Open Questions

None.

## Final report

The ledger: 1203 lines before, 1212 after; 197 claims, 5 struck, as before.
`git grep -n -w -i -E 'levels?|edges?'` finds nothing in the ideas file, and in
the ledger 21 lines: the owner's quotes (213, 215, 216, 236, 261, 271, 276,
288); LEVEL_OUTPUT_NAME saying its ruling and what stays (259, 260, 267, 268);
struck claims (391 to 393, 665, 668, 998); Kubernetes's "level-triggered"
(589); Python's "module-level function" (381, 1174). `check.py` of 025 is as
clean as before (one more token, the account's CHANGES); every `<-` label is
defined once. `llm.kb-validate docs/dev .claude`: 266 files, 0 errors.

Other agents' files that cite a renamed label: the kernel session's
`docs/dev/mealy-kernel/docs/tea-par.md:19` (EDGE_AS_OPTION); line 55 of
`python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
(EDGE_LEVEL); and your done records of units 001, 011, 013 and 014.

Stale in the ledger, found and left, since the account moved after unit 025:
THINNING_SAMPLED and TEA_REWRITTEN say law 7 is by hand and owed of the Lean,
where the account's HOLD_SOUND cites its proofs and LEAN_OWES owes nothing;
KERNEL_ORACLE says 1200 generated traces, LEAN_OWES 1800. I would next rename
SOURCE_PORTS, which says nothing of a port.

[plan]: ../kernel-to-tea-bridge.md
