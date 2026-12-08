---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences, 2026-12-07; "Vetoable, not waiting", items 11, 12, 17, 20
  - python/docs/dev/claims.kb/design.md # the principles; read principles/ and architecture/a-composite-is-a-machine.md
  - python/.claude/rationalize.kb/2026-12-08-060-views-in-their-places.md # its Final report: what landed last
  - python/tea/ # par.py, machine.py (Placed, within), host.py, wire.py, trace.py
  - python/counter.py
  - python/book.py
  - python/canvas.py
  - python/ask.py
  - spec/README.md # "Composition"
  - measure/README.md # read only: how the scorer is run
---

# A row of machines, with places as indexes: probed

**Parent:** [the plan](../rationalize.md) (sixty-first)

## Problem Statement

The owner has renamed `Par` and planned a row of N parts, in words to the
kernel session on 2026-12-08:

> [!@bukzor] 2026-12-08: "what's the name of the singular form of Par?
> Machine? If so, the suggested names would be MachinePair,
> MachineParallel"

> [!@bukzor] 2026-12-08: "plan a RunParallel that extends it to N arguments,
> with a proof comparing it to a tree of pairs"

> [!@bukzor] 2026-12-08, tentative in their own words: "places become
> indexes, i think. it might simplify to make MachinePair match that in
> that aspect?"

> [!@bukzor] 2026-12-08, on what Python's types can say of a row: "we have
> no dependent types in python, so some looseness is a bit unavoidable. As
> long as we can assert such things at runtime, and the formal proofs are
> simple and rational then it's good enough."

The names are ruled: `Par` becomes `MachinePair`, and `MachineParallel` is a
row of N parts. Whether places become indexes, and whether the pair then
matches the row, is this probe's question. It is a probe: nothing in the
real tree changes but this file.

Today a pair's places are two classes, `First` and `Second`, and the type
checker knows a pair's messages exactly: `First[M1] | Second[M2]`. That
exactness is what refuses a hand-written parent that drops a place, and a
host that leaves a placed cause unperformed. Find out what a row can keep
of it.

Build, as full copies of `python/` and `spec/` at `HEAD` under
`trash/061/`, each until its checks pass (`rationalize.kb/CLAUDE.md` says
which):

- `base/`: `HEAD`, with `Par` renamed `MachinePair` and nothing else. This
  is the rename landing alone; count what it touches.
- `row/`: `MachineParallel(p0, ..., pn)` with places as indexes, in the
  plainest form you can find, and `MachinePair` made to match it (a pair's
  places are then indexes too). Decide by building whether the pair is
  defined by the row, the row by pairs, or each on its own; say which and
  why.
- one more tree if a contending form earns it (for instance: the pair
  keeps `First`/`Second` and exact types, and only the row uses indexes).

Questions to answer by what you built, not by argument:

1. What can the type checker still say of a row's messages, causes and
   view? Try what Python has (an index that is a `Literal`, overloads for
   small N, a variadic type parameter, a loose `int`) and say, for each,
   what the checker refuses and what it lets through. What it lets through
   must be asserted at run time, naming the fault
   (`python/docs/dev/claims.kb/design/principles/`, `types-carry-the-bounds`,
   `total-by-assertion`, `a-check-outlives-the-checkers-word`): build those
   assertions and a test for each.
2. The same hard cases as unit 059, on each tree, as tests: two counters
   (one's click reaches only it); three parts as a row and as a pair of
   pairs; a hand-written parent that drops a place; the counter beside the
   book; the canvas; a key the world gives, held by two parts; an arena
   giving through `within` and one unwrapping by `.value`.
3. A row of three beside a pair of pairs of the same three: are their
   traces the same up to renaming places? State the renaming. This is the
   law the kernel session is proving separately; state it as the Python
   shows it, and say where the Python cannot show it.
4. What do the wire and the traces under `spec/` become? Regenerate them
   (`uv run python traces.py`) and count the lines changed, by file. Does
   the vocabulary read by place (`wire.py`) still work when a place is an
   index? Two parts that each define `View`?
5. What does the scorer read (`measure/`, read only), for `tea/` in each
   tree?
6. What does an author of a program, of a hand-written parent, of a host
   and of an arena write differently? Show the counter-and-book pair and
   the canvas beside their `HEAD` forms.

Report, at most 80 lines: one table of the trees by the hard cases (right,
refused by the checker, refused at run time, or silently wrong); for each
tree the lines in `tea/`, the scorer, the trace lines changed, and the
sentences of the spec's "Composition" that change, old beside new. Then
which form you would take, judged by the owner's two sentences and the
principles ledger, the strongest case against it, and whether the rename
should land alone first or together with the indexes so that the traces
change once.

Do not open, at any commit: `docs/dev/mealy-kernel/machine-parallel.md`,
`docs/dev/mealy-kernel/machine-parallel.RowCheck.lean`, anything under
`docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/` numbered 022,
`docs/dev/formalization.md`, `docs/dev/formalization.kb/`. They hold a
second account, written blind to this one, and the two are compared
afterwards. The owner's words above are quoted from the first of those
files; you need nothing else from it.

Commit this file only; do not push.

**Scope (only these files):** this file; `trash/061/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
