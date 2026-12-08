---
managed-by: Skill(llm-subtask)
status: open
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

- [x] 1. Six labels renamed, nothing else changed
- [~] 2. The ledger restated: IO; COMPOSE and RECONCILIATION; MAPPINGS and
      TEA_RELATION; CONTRACT to PROOFS; the head note and LEVEL_OUTPUT_NAME
- [ ] 3. The ideas file restated
- [ ] 4. The checks, and this record

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
