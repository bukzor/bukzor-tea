---
managed-by: Skill(llm-subtask)
status: done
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

- [x] 0. Reflowed, no word changed · 1. Names · 2. The notes · 3. The rulings
      · 4. One home per fact · 5. The head note. Each is one commit.

## Decisions

- The notes are thirteen: three of `grep`'s sixteen were the head note's and
  LEDGER_FOLLOWS's. A ruling that resolves a note is filed with it, in step 2.
- REQ_RESP quotes the owner unsigned: their word is "I suspect", and the
  Python's ledger signs CAUSE_ONLY_CAUSES as an agent's.
- Three claims are new and mine: ROW_IS_LOCKSTEP (what COMPOSE_OPERATION's note
  asked: the row is this theory's lockstep operator, unwired), FAIL_REST (what
  FAIL_POLICY said beyond the ruling), CANVAS_ACCEPTED (points at unruled 01).
- Labels that now mislead are kept (KERNEL_ORACLE, LATE_REPLY): others cite them.
- KERNEL_ORACLE and TEA_REWRITTEN are certified by their sessions' runs and
  your reviews, and say so. I reran neither: the kernel's tree was mid-edit.

| Label | What | Where the fact lives |
| --- | --- | --- |
| SOURCES_NAMED! | amended; `(todo)` off | "we don';t need to (necessarily) subscribe to seeing the result of an event we caused" (owner, 2026-12-06, plan unit 012): no reply route; the account's RUN, step 3 |
| CHECKED_MEMBERS! | amended | "routes" to "names": "using classes for subscriptions, encoded to an idnetifier-string" (owner, plan unit 016) |
| FAIL_POLICY | amended, `+` to `!` | "the first reading is right; you nailed it" (owner, 2026-12-07); the Python's FAILURE, the account's FAIL |
| PAIR_AND_PARALLEL!, ACCEPTANCE! | amended | names only; "counter-plus-HTTP is owed" to "both are owed", the state in CANVAS_ACCEPTED |
| REQ_RESP, INIT_AT_STARTED | pointer | the Python's CAUSE_ONLY_CAUSES; STARTING_IS_AN_EVENT |
| REPLAY_TRACE, SHAPE | pointer | MONITOR, WIRE, TRACE; TEA_IS |
| PLACES_AS_INDEXES | pointer | PLACE; the plan's items 22, 25 |
| ROW_IS_TREE, PAR_IS_KERNEL_PAR | pointer | PAR, PAR_TERM, PAR_CONGR, PAR_ASSOC |
| ROW_RUN, RUN_OF_PAR (`?+` closed) | pointer | PAR_RUN |
| PAR_LANDED, PARENT_CAUSES | pointer | OUTPUT_PLACED, GIVES_THROUGH, BY_HAND |
| PYTHON_PRICE, PLACE_BESIDE (`?+`, declined) | pointer | PREMISES; PLACE_BESIDE |
| VIEW_INPUTS_UNPLACED, VIEWS_PLACED, VIEWS_PLACED_PREMISE | pointer | same label; VIEW_MAP, VIEWS_PLACED; ARENA_WITHIN |
| VOCABULARY_COLLIDES, RUN_CONGRUENT | pointer | NAMES_BY_PLACE; RUN_CONGR, RUN, RUN_TERM |
| THINNING, THINNING_SAMPLED (`?+` closed) | pointer | NOOP, FILTER; the account's THINNING, HOLD_SOUND |

None struck. Restated to what stands, as each step's commit lists: DATA_PORTS,
ROUTE, the runtime rules, KERNEL_ORACLE, V0_BUILT (2); SAMPLED_OUTSIDE_CORE,
READINGS, RULE_HOMES and the smaller ones (4); LEDGER_FOLLOWS's three (5).

## Open Questions

- LEVEL_OUTPUT_NAME, the owner's, has no file in `unruled.kb/`. None is new.

## Final report

The ledger, at its step 5 commit: 1193 lines before, 1175 after; 195 claims, 5 struck.
`python3 trash/bridge-025/check.py` is clean: no note left, each `<-` label
defined once here or in the kernel's `claims.md`, no ring, every path found,
every other label the account's or the Python's; the old names remain in one
line, the owner's. **`llm.kb-validate docs/dev` fails**, 38 errors, none mine:
"No schema found", all under `mealy-kernel/`. This file and the ledger pass.

Found outside my scope, by owner:
- `python-rationalize`: its ledger's DENSE_SOURCES says the machine names no
  sampling, and `tea/core/machine.py` has `samples` since 063
  (SAMPLED_OUTSIDE_CORE, recertified). Its `owner-goals/views-placed.md` points
  here for the owner's words: VIEWS_PLACED is an agent's, and a pointer now.
- The kernel session: `claims.md`'s TEA_PROGRAM names `7876410` and
  `/python/tea/changes.py`.
- Mine: I would next rename those two labels, and fold RUN_OF_PAR into ROW_RUN.

[plan]: ../kernel-to-tea-bridge.md
