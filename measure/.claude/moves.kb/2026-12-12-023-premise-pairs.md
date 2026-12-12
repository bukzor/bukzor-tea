---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/CLAUDE.md
  - measure/.claude/moves.kb/2026-12-11-020-held-out-pairs.md
  - measure/formalization.md
  - measure/simpler.md
  - measure/test/examples/draw-packet.py
---

# `premise-pairs`: two crossed pairs for PREMISE_TEST

**Parent:** <https:../moves.md>; `simple-f11n`'s PREMISE_TEST? in
`measure/formalization.md` (3f9ed02), answering WORLD_PREMISE? and
JUDGED_WITH_CALLERS in `measure/simpler.md`

## Problem Statement

Build two new pairs under `measure/test/examples/premise-test/`, as brief
020 built the eight (its record says how: layout, `pyproject.toml`,
`pnpm run record:examples`), each pair a 2 by 2 written whole (one
function) or split (each rule its own function, with a composer):

- `whole-or-split--2x2-sum--whole-codebase`: two rules of two cases each,
  on two separate parameters, their finished results added. Its twin by
  count is `moves/cut/good-untangled--2x2`.
- `whole-or-split--2x2-product--unseen-callers`: the same, the results
  multiplied. Its twin by count is `held-out/whole-or-split--2x2-product`.

Each counts as its twin by `formalization.certification.d/structure.rule.md`
and `untold.rule.md` (frozen at 75838a3): check by your own hand count,
kept in `trash/023/`. Fresh domains and names, neither twin's, nothing
naming a side's merit; names out of the test (`.claude/todo.kb/2026-12-11-001-*.md`,
"Before the owner judges", item 4).

Each pair holds a `premise.md`, one or two sentences, which the draw shows
under its heading on both sides:

- the sum: "This module is the whole codebase: no code outside it refers
  to it."
- the product: "This module is one part of a larger codebase: code not
  shown imports it and calls its functions."

Do not draw the packet nor write a key, and do not read
`held-out/packet/` or `held-out/VERDICTS.md`. Add the two pairs' rows to a
short `premise-test/README.md` table as 020's README has them (pair, what
differs, its twin).

Scope: `measure/test/examples/premise-test/`, this file, scratch in
`trash/023/`.
