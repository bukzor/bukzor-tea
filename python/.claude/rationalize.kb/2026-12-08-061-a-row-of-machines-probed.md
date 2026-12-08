---
managed-by: Skill(llm-subtask)
status: done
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

Read at `121de42`; `python/` and `spec/` unchanged since `3646d3a`. Trees:
`trash/061/{head,base,row,pair}/{python,spec}`, each passing the checks; type
probes and their output in `trash/061/typing/`; `score-*.out`, `compare-*.out`.

- [x] `head/` (104 tests) and `base/`: `Par` renamed, 104 pass
- [x] `row/`: places as indexes, the row, the pair as the row of two; 118 pass
- [x] `pair/`: the pair keeps `First`/`Second`, a row of one type at
      `At(value, place)`; 120 pass
- [x] `hard_test.py` and `{row,pair}_refused.py` in each; every new assertion
      and the law seen red by mutation (`trash/061/mutate.py`)

## Decisions

- `row/`: `Placed[Index, Value](place, value)`, `Index` a declared covariant
  `TypeVar` bound to `int`, as `Value` is. A `Literal` index is the only
  form that keeps the pair exact: `match` narrows on `Placed(0, m)`, and a
  wrong, `int` or `bool` index is refused (`typing/literal_probe.out`).
- The pair is defined by the row. The row's body is untyped (a `Part`
  protocol of `Callable[..., ...]` members); its type is said by overloads of
  `__new__` returning `Machine[...]`: exact for two and three unlike parts,
  `Placed[int, M]` for any number of one type. `MachinePair` is the row's
  subclass with the two-part signature. No cast, `Any` or ignore; the
  overloads are the one claim nothing checks against the body, and the
  property test (`par_test`, rows of two and three) is what checks it.
  Row by pairs was not built: its places nest, so they are not indexes.
  Each on its own is `pair/`.
- A variadic parameter cannot type the row (`typing/variadic.out`: no bound
  makes `*Parts` machines, and `Machine[*States, ...]` is not allowed);
  `Machine` is invariant in state and message, so a loose row takes only
  parts of one type.
- `testing.run` and `traces.traced` take `Performs[Caused]`, as `Host`
  does: pyright solves `Anywhere[P]` against `Placed[L0, C] | Placed[L1, C]`
  by taking the second place for the cause (`typing/anywhere_probe.out`).
  `pair/` hit it too, for a row's `At[Never]`.
- `row/` wire: `Vocabulary(classes, places=(v0, v1))`, by index; `wire.py`
  now names `Placed`. `pair/`: unchanged, as a row's parts share classes.
- `pair/`: `within` gives `replace(self, value=event)`, so `_placed` goes.
- Spec: only "Composition", the law and the wire's passages, in each tree.

## Open Questions

- In `row/`, `MachinePair` adds nothing `MachineParallel(a, b)` lacks but its
  name: delete it, or keep it as the owner's word?
- Overloads stop at three; each more is about 12 lines. Export `At0..At2`
  aliases for authors, or keep `tea.Placed[Literal[0], M]`?
- An event the world gives past a row's end is held by no part and dropped
  silently, as any event no subscription gives. Is that the rule wanted?

## Final report

Checks pass in every tree. Rows below: right, checker (refused by it), run
(refused at run time), silent (silently wrong), n/a.

| Hard case                                   | base    | row             | pair         |
| ------------------------------------------- | ------- | --------------- | ------------ |
| two counters, a click reaches one           | right   | right           | right        |
| three as a row, click the middle            | n/a     | right           | right        |
| three as a pair of pairs                    | right   | right           | right        |
| parent's view forgets a place               | checker | checker         | checker      |
| counter beside the book                     | right   | right           | right        |
| canvas                                      | right   | right           | right        |
| key the world gives, held by 2 / 5 parts    | right   | right           | right        |
| arena gives through `within`                | right   | right           | right        |
| arena unwraps by `.value`                   | silent  | silent          | silent       |
| place past the row: 2-3 parts / more        | n/a     | checker / run   | n/a / run    |
| negative or `bool` place: 2-3 / more        | n/a     | checker / run   | n/a / run    |
| an `int` variable as a pair's place         | n/a     | checker         | n/a          |
| a state of another row's length             | n/a     | run             | run          |
| the world gives past the row's end          | n/a     | silent (dropped)| silent       |
| cause unperformed, in a pair or row         | checker | checker         | checker      |
| four unlike parts in a row / two unlike     | n/a     | checker / right | checker      |
| row of three = pair of pairs, renamed       | n/a     | right           | right        |

| Tree | `tea/` lines | scorer | trace lines changed | tests |
| ---- | ------------ | ------ | ------------------- | ----- |
| base | 1296 (+0)    | 355    | 0                   | 104   |
| row  | 1386 (+90)   | 382 (+27) | 61: ask two-side-by-side 32, counter-and-book 17, run-pause-step 8, key-and-frame 4 | 118 |
| pair | 1406 (+110)  | 391 (+36) | 0                | 120   |

The rename alone touches 18 files, 56 lines (13 code, the README, one claim,
3 spec READMEs), no trace. Scorer run from `measure/`'s working tree.

The wire in `row/`: `{"Placed": {"place": 0, "value": V}}`, a view
`[{"Placed": {"place": 0, ...}}, ...]`, `{"InPlace": {"place": 0, ...}}`.
Two parts that each define `View` read by index, at depth two too.

The law, as the Python shows it: `MachineParallel(a, b, c)` records what
`MachinePair(a, MachinePair(b, c))` does with `Placed(i, x)` for `i > 0`
renamed `Placed(1, Placed(i - 1, x))`, `InPlace` likewise, and the view's
last two nested (48 records, `hard_test.py`). In `pair/`: `At(x, 0)` is
`First(x)`, then `Second(First(x))`, `Second(Second(x))`. It cannot show:
all programs (one script, sampled); that the renaming is onto (the pair of
pairs takes `Placed(1, m)`, to `b` and `c` both, which no row event is).

Spec "Composition", old / new (`row/`; `pair/` only adds a paragraph):
- "`MachinePair(first, second)` ... is two side by side" / "`MachineParallel(p0,
  ..., pn)` is a row ...; `MachinePair` is the row of two".
- "a value placed, `First(value)` or `Second(value)`" / "`Placed(i, value)`".
- "`update((s1, s2), First(m))` is `first.update(s1, m)`, each cause
  `First(c)`" / "`update(s, Placed(i, m))` is `pi.update(si, m)`, each cause
  `Placed(i, c)`"; the view and `InPlace(i, s)` likewise.
- "`Second(First(m))`" / "`Placed(1, Placed(0, m))`; in a row of three,
  `Placed(1, m)`".
- New: what the checker knows (index exact to three parts; `int` beyond, of
  one type) and what the run asserts.
- Law: "if `a ≈ a'` and `b ≈ b'`, then `Par(a, b) ≈ ...`" / "if each `pi ≈
  pi'`, ...", plus the renaming above.
- Wire: "`within={First: v1, Second: v2}`" / "`places=(v0, v1)`".

Authors (`row/` beside `HEAD`): the counter-and-book pair changes only its
name. The canvas: `tea.First[ClockMessage] | tea.Second[Action]` becomes
`tea.Placed[Literal[0], ClockMessage] | tea.Placed[Literal[1], Action]`, and
`tea.First(x)` becomes `tea.Placed(0, x)`. A parent written by hand names its
fields' places by `Literal`, and cannot name its parts' type as
`MachinePair[...]`, which is no longer generic. A host writes nothing new. An
arena writes `within` as before, but a placed constant outside a typed
context widens to `int` and must be annotated (`canvas_test.RUN_THEN_STEP`).

I would take `row/`. By the owner's two sentences, one kind of place, one
placed subscription and one composite in place of two each; by the ledger,
`FOLD_KINDS`, with `TYPES_CARRY_BOUNDS` kept for every case `HEAD` refuses,
and `TOTAL_BY_ASSERTION` for the rest. The strongest case against: a pair's
exactness moves from a typed body to overload signatures nothing checks,
and pyright's solver already misread an indexed union once; `pair/` keeps
the traces and author types as they are. Land the rename alone first: it
changes no trace, so the traces change once either way.
