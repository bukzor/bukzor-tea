---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/claims.kb/generalized-mvc.md # whole: the file you change. Its head note says what each `// re-evaluate` note is
  - docs/dev/formalization.md # whole: the formal account, current where it and the ledger both state a law
  - docs/dev/formalization.kb/CLAUDE.md # how the account is read, and its abbreviations
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-020-the-two-accounts-reconciled.md # its Final report: where the ledger and the account differ in labels
  - python/docs/dev/claims.kb/design.md # the Python's own ledger; its claims are files under `design/`
  - python/.claude/rationalize.md # "The owner's rulings", "Vetoable, not waiting", "From the reconciled account"
  - python/README.md # how `tea/` is cut
  - spec/README.md # as needed, for what a claim of the ledger says of the design
  - docs/dev/unruled.kb/ # the two questions that wait for the owner
---

# The ledger follows the Python: its one pass

**Parent:** [the bridge plan][plan]

## Problem Statement

`docs/dev/claims.kb/generalized-mvc.md` is the design's claim ledger, and its
`!` claims are the owner's goals. It states the design as it stood on
2026-12-04. The owner then reshaped the design in the Python, which settled, and
a formal account of it was written (`docs/dev/formalization.md`, restated for
this commit at `b940238`). The ledger's
head note has promised one pass that follows the Python (LEDGER_FOLLOWS). This
unit is that pass.

Load `Skill(llm-claims)` first: the ledger is in its notation, revised in place
in the present tense, and a retracted claim stays visible, struck.

The reference is the Python and `spec/` at `3cab9bb`. Read that commit and not
the working tree, which another unit may be changing: `/trash/3cab9bb/` is a
clean export of `python/` and `spec/`. `python/.claude/` and
`python/docs/dev/claims.kb/` are read at HEAD.

What the pass does, each a step a reviewer can read alone, committed apart:

1. **Names.** The ledger says `Par`, `First` and `Second`. The Python has
   `MachinePair`, the row `MachineParallel`, and places as indexes
   (PAIR_AND_PARALLEL, PLACES_AS_INDEXES). Restate each claim in the names the
   Python has; the owner's quoted words stay as they wrote them.
2. **Each `// re-evaluate` note**, sixteen of them. For each, read what the
   Python holds in its place and whether the owner has ruled, and then restate
   the claim, strike it, or keep it and drop the note. None is left.
3. **The owner's rulings.** Those quoted in the Python's plan under "The
   owner's rulings" that change a claim here are filed where they govern,
   quoted, as `!`. Where a ruling retires a `!` claim, the ledger's writer may
   amend it to what the owner now means, keeping their sense; you write for
   the coordinator, who is that writer, so list each such amendment in your
   record, with the words that warrant it.
4. **One home per fact.** A claim that states what the account or the
   Python's own ledger now states is cut to a pointer: its label kept, one
   sentence saying what it is, and where it is stated. The owner's goals stay
   here in full, as do the claims no other file makes: the surveys of
   published systems, the mapping to domains, the relation to the kernel, the
   sibling efforts, acceptance. Unit 020's Final report names where the two
   files' labels differ; say in the pointer which label of the account it is.
5. **The head note** then says that the ledger has followed, and of which
   commit, in place of its warning.

A claim that the Python and the account contradict, and on which no owner's
ruling bears, is a finding: restate it as open (`?`), say what would close it,
and list it in Open Questions. Do not settle a goal of the owner's by
inference. A claim that turns on either question in `docs/dev/unruled.kb/`
stays open and points there.

Your record holds a table of every claim struck, cut to a pointer or amended:
its label, which of the three, and where the fact now lives. That table is
what the coordinator reviews the diff by.

**Checks:** no `// re-evaluate` is left; every label after a `<-` is defined
once in the file; `Par`, `First` and `Second` remain only inside the owner's
quoted words or a struck claim; every path and label the ledger cites exists;
`llm.kb-validate docs/dev` passes. Say the ledger's line count before and
after.

**Scope (only these files):** `docs/dev/claims.kb/generalized-mvc.md`; this
file's sections below; scratch in `/trash/bridge-025/`.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
