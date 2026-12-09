---
managed-by: Skill(llm-subtask)
status: open
---

> **Good enough to use**, 2026-12-07, by the session `design-scorer`
> (`measure/`, the model in [`measure/README.md`][model]; the plan's record is
> `git log -- measure/.claude/`). Items 1-6 below hold: `score`, `compare` with
> its flag, names by scope, the properties as tests, 4 of 5 labelled pairs
> ranked rightly, 0.7 s for all of `calibrate`, standard library only. Since
> 2026-12-08 in TypeScript on basedpyright, pinned (`measure/.claude/typescript.md`;
> the owner's call): item 6 reads "basedpyright, pinned"; `score` on
> `python/tea` 2 s, `calibrate` 6 s, deterministic.
>
> What the sprint settled, as drafts in the README: a part is a function or
> method; a component (statements sharing no data) scores its paths, each
> weighted by what it gives; a part adds what it names directly, never
> transitively. The output is the rows, heaviest first, and a total.
>
> Next, by increments, each kept if `calibrate` does not fall:
>
> - [ ] For the owner: pair 022 (`measure/pairs.tsv`): its words judge the
>       formalism. Simpler, or not a pair? Ranked rightly since unit 003, by
>       one point (`measure/claims.md`, PAIR_022).
> - [ ] The moves of a change of presentation, each a simplification
>       ([!@bukzor] 2026-12-08: "it would be excellent if our scorer
>       would/could make them quantitative"): the plan
>       `measure/.claude/moves.md` holds the scorer's work toward it, in
>       order; the design ledger `measure/claims.md` its claims and open
>       questions.
> - [ ] A cut found from the scorer's evidence, and the scorer's heaviest
>       part lighter after the cut than before: two criteria moved here from
>       the layering sprint at its close ([!@bukzor] 2026-12-09: "those look
>       to me like concerns that 'should have' gone to the scorer";
>       `.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md`, c6cd70f).
>       The cut it tests against is `python/layering.py`'s table.
> - [ ] Removability: the owner's reason for more parts ("especially since
>       it makes extraneous/optional parts easier to remove/optionalize")
>       has no term. A split between concerns that share no data never
>       lowers the score (`measure/formalization.md`, SPLIT_WITHIN).
>       Candidates: rung 4, the cost of deleting a part by experiment; or a
>       charge for the components a part bundles, which a reader of one must
>       step past.
> - [ ] The scorer against the formal model: the model is Python
>       (`measure/formalization.*`, the session `design-scorer-lean`), the
>       scorer TypeScript, and nothing checks the one computes what the
>       other proves of. A guard: the model's listed cases as fixtures the
>       scorer's tests also run. The owner, 2026-12-09: "we'll periodically
>       check between them"; and: "you may use the formalizer as a resource,
>       ask it for double-checks of claims that 'should be' true but are
>       uncertain in just prose".
> - [x] Test support inside the package (`tea/testing.py`, `tea/fixtures.py`)
>       is excluded with the tests, by name only: decided at the
>       coordinator's direction, amended by the owner (2026-12-07), the rule
>       and their words in the model.
> - [ ] A defect: a nested `def put` does not join a later `return put`
>       (a definition's name is no mention), so its component pays the
>       return annotation twice (`measure/.claude/moves.kb/2026-12-09-008-*`).
> - [ ] A defect: a nested function's cases count nowhere (a closure with a
>       three-way branch adds 0), so a part can hide cases in one. Score each
>       nested function's paths into its enclosing part, by the properties.
> - [ ] A second body of code with judgments on record: five pairs of one
>       hand are few. If it imports third-party packages: a tree read from
>       git is checked without the package's `.venv` (unit 004), so its
>       `names` may differ from the same tree read from its directory.
> - [ ] The wiring term against a declared layering. The layering
>       session's claims, unruled (`layering/policy.md`, the claims since
>       2161cbe): DECLARED_ONCE, a layer's edges are written once,
>       in its dependency list (DIST in `layering/python-claims.md`: a
>       distribution's), and every enforcement reads that; EDGE_SUBMODULE
>       keeps a submodule per edge. SIZE leaves a layer's size and a graph's
>       density to this scorer to weigh, so the term must see both. It reads
>       the declared edges from each distribution's dependencies and the
>       actual ones from the checked program. Meanwhile `names` counts
>       direct edges. (Pointer from `generalized-mvc-boss`, 2026-12-08.)
> - [x] Done 2026-12-08 (`measure/.claude/typescript.md`, closed). The core on basedpyright's evaluator, in-process, in TypeScript
>       ([!@bukzor] 2026-12-07: "i'd want to use pyright for the core";
>       "Why would we not be in typescript at that point?"). Two spikes, on
>       `python/tea`: the language server finds 44 edges the syntax resolver
>       misses, the in-process core the same 252 edges in 0.05 s after a 1.3 s
>       check, types as data, a deletion experiment in ~30 ms. All of the
>       scorer moves to TypeScript, the recommendation accepted with the rest
>       ([!@bukzor] 2026-12-08: "i accept all recommendations tentatively,
>       hereafter"): the plan `measure/.claude/typescript.md`. Item 6 then
>       reads "basedpyright, pinned" for "the standard library only".
> - [x] After the port: the model against its refutations,
>       `measure/test/examples/README.md` (21 of 51 cases, by unit 006). The
>       properties: done 2026-12-08. A name counts per component, so a merge
>       or a move between parts naming one definition keeps the total
>       (`calibrate` unchanged, 5/5 and 4/5); the model's claim that a 3×3
>       split gains was wrong in its arithmetic, and now reads from 3×4, 3×3
>       even, until widths price a name. The path rules: done 2026-12-08,
>       all nine (`measure/.claude/moves.md`, unit 003); `calibrate` 5 of 5,
>       pair 022 by one point. They missed `finally` after a return, `while True`,
>       exits not spelled `return`/`raise`, a caught `raise`, nested
>       conditional expressions, a `break` through a loop's `else`, guards'
>       own branches. Each fix kept if `calibrate` does not fall.
> - [x] Done 2026-12-08 (c2139da). A defect: a `match` arm is irrefutable only as an unguarded bare
>       capture or wildcard, so `case 1 | _:` and `case x as y:` add a
>       fall-through arm that cannot run. Pyright's `isIrrefutable` is right;
>       adopt it after the port, kept if `calibrate` does not fall (unit 003).
> - [ ] Rung 2: widths, now the design ledger's WIDTHS theory
>       (`measure/claims.md`) and the plan's "Widths" step.

[model]: ../../measure/README.md

# Brief: a scorer for what a reader must resolve, per part

> [!DRAFT] agent-authored 2026-12-07 by the session `gmvc-layers`, for a sprint
> the owner runs interactively. Vetoable throughout. The prototype,
> [`score.py`][score], is in a directory ignored by git: the sprint's first
> step moves it to the sprint's home. That is `/measure/`, unless the owner
> names another (the coordinator, 2026-12-07).

## What is measured

The owner's criterion for a design, in place of "smaller" (2026-12-07: "More,
simpler parts is often overall simpler. Especially since it makes
extraneous/optional parts easier to remove/optionalize"), from their strawman
"a sum of a measure `f(input entropy, output entropy)` across all components".

The target, which no tool computes exactly:

- **Per part**: how many behaviours its type permits, as a logarithm. Roughly,
  what it can tell apart of what it is handed, times the entropy of what it
  may give, with its state on both sides. A part generic in `T` cannot
  inspect `T`, so `T` costs it nothing; a part handed `object` can tell
  everything apart.
- **Wiring**: which parts may name which. A tangle has simple parts and a
  complex graph, so a sum over parts alone misses it.

Two properties any approximation must keep, since they are why the criterion
was chosen:

- Splitting a part across a cut that little crosses lowers the score.
  Merging two parts that share nothing never lowers it.
- Moving a concern from one part to another, unchanged, does not lower it.

## The prototype

[`score.py`][score]: per top-level definition of a package, from the syntax
alone, four counts (the definitions it names, transitively; its branch
points; its mentions of `object`; the attributes it assigns on `self`) and a
composite of them with arbitrary weights.

    cd python && uv run python ../trash/measure/score.py tea --rows

Run on `python/tea` over ten commits, it rates `Pump` the heaviest part at
each, falling at three units the owner approved as simplifications (012, 031,
033). That is all the validation it has.

Its defects, each a reason it is not yet usable:

- Names are matched flat. A parameter named like a top-level definition
  counts as naming it: `SyncPerformer` scores 54 for its parameter `gives`.
- The total sums transitive closures, so it grows with the number of parts,
  and breaks the first property above. Only the per-part maximum is
  trustworthy.
- A class is one part, however many methods it has.
- It has no wiring term, no tests, and no way to compare two trees.

## Good enough to use

1. One command scores a package directory: a row per part, each column
   shown, and a summary.
2. One command compares two trees (two directories, or a revision against
   the working tree): each part's change, and a flag where score moved
   between parts while the heaviest part did not get lighter.
3. No false naming on `python/tea`: names resolve by scope.
4. The two properties above hold, as tests over small made-up packages: a
   merge of two unrelated parts, a split of a part that tells apart a
   product, a concern moved whole.
5. It agrees in sign with the labelled pairs below.
6. Seconds to run, deterministic, the standard library only. A rung that
   needs the type checker is optional and says so.

## Ready to improve by increments

- Each column is one function of a part, whose docstring names the quantity
  it stands in for. A better approximation replaces one column and touches
  nothing else.
- Labelled pairs live in a file: two revisions and which the owner judged
  simpler, with their words. A `calibrate` command reports how many pairs
  each column, and the composite, ranks rightly.
- A change to the scorer is kept if that count does not fall. A pair the
  scorer ranks wrongly is either a defect of the scorer or a question for
  the owner; the file records which.
- The tests are the properties, never a snapshot of scores.

The rungs, each standing closer to the target than the one before:

1. Names by scope; a part is a function or method.
2. Width of each parameter and result from its annotation: a type parameter
   nothing, a `Literal` the logarithm of its cases, a union the sum, a
   dataclass the product of its fields, `object` the maximum.
3. The same from the type checker's inferred types.
4. Cost of deletion, by experiment: remove a part, count the type errors
   outside it.
5. For a small finite part, its behaviours counted exactly.

## Labelled pairs to start from

From this repository's `python/`, by the plan's record of the owner's words
([`rationalize.md`][plan], "The owner's rulings"). Find each unit's commits
with `git log --oneline -E --grep '\b0NN\b' -- python`.

| Unit | The owner | Expect |
| --- | --- | --- |
| 012, a command only causes | their own proposal | falls |
| 031, edges only | "Sounds good. Let's go." | falls |
| 033, held is one rule | built on the fifth review; unruled | falls |
| 016, an event is its own class | reversed by 019: "is class-based subscriptions helping us more than it's causing pain?" | 019 below 016 |
| 021, a fast pump and its reference | removed by 031 | 031 below 021 |

Five pairs from one repository are few and of one hand. A second body of
code with judgments on record is wanted before any weight is trusted.

## Open, for the sprint

- What a part is: a function, a class, a module, or each at its own level.
- Whether the output is one number at all, or the columns and the heaviest
  parts, read by a person.
- The wiring term: edges counted, edges against a declared layering, or the
  cost of deletion (rung 4), which measures the same thing by experiment.
  What a declared layering is comes from [the layering sprint][layering],
  which runs beside this one.
- Whether tests are scored. A rule that can be tested only through three
  other parts is evidence about those parts.

[score]: ../../trash/measure/score.py
[layering]: 2026-12-07-001-How-to-layer-Python.md
[plan]: ../../python/.claude/rationalize.md
