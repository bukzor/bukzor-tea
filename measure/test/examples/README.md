# Examples: attempts to falsify the scorer's claims

> [!DRAFT] agent-authored 2026-12-08 by unit 006 of `design-scorer`
> (`../../.claude/typescript.kb/2026-12-08-006-examples.md`), vetoable.

Small made-up packages, each an attempt to falsify one claim the design
makes. A **case** is a directory holding a `pyproject.toml`, whose first line
names the claim it attacks and what the claim predicts there, and one package,
its only subdirectory. Beside them, written by `../../src/record.ts` and never
by hand: `diagnostics.json` (the basedpyright CLI at the pin) and `rows.json`
(the scorer's rows, with the names each part resolves). A before/after pair
is two cases, `before/` and `after/`.

    pnpm run record:examples        # from measure/: every case; a change is reviewed as a diff

`../../src/program.test.ts` checks each case's diagnostics against
`checkPackage`, and `../../src/examples.test.ts` its rows against `score`. A refutation stays as the case that shows it; its recorded
expectation is what the tools give today.

## The claims

Survived: the tools gave what the claim predicts. Refuted: they did not; the
case's `rows.json` shows by how much. The verdicts are the retired Python
scorer's, judged in unit 006; `rows.json` is the TypeScript's since unit 005
(`../../.claude/typescript.kb/2026-12-08-005-parity.md`), which differs in
`names` only, as that unit classifies (through types, the subclass's and the
MRO's edges, and edges the Python missed or the port misses), save where the
Python raised (`regression/dead-code-after-empty-return`, and the message of
`checker/syntax-error`).

**Paths** (`../../README.md`, "The model"; `columns.paths`): sequential
branches that both continue multiply, an exit adds the paths that reach it,
arms add, a loop is its body's cases, a `continue`/`break` adds like an exit
and continues past the loop, a comprehension counts as the loop it
abbreviates.

| case | predicts | gives | |
| --- | --- | --- | --- |
| `paths/nested-conditional-expression` | 3, as its if/elif/else | 4 | refuted: nested conditional expressions multiply |
| `paths/loop-else-break` | 3 | 4 | refuted: a `break` is taken through the loop's `else` |
| `paths/finally-after-return` | 2 | 1 | refuted: a `finally`'s branches miss the paths that returned |
| `paths/while-true` | 2, as without the dead branch | 3 | refuted: code after `while True` without `break` is counted |
| `paths/exits-not-spelled-return` | 6 each | `raise` 6, `assert` 4, `sys.exit()` 8 | refuted: only `return`/`raise` exit |
| `paths/caught-raise` | 2 each | `try` 3, `suppress` 1 | refuted: a caught `raise` is counted as an exit |
| `paths/short-circuit` | 2 each | `or` 1, conditional 2 | refuted: `and`/`or` tell nothing apart |
| `paths/match-corners` | 3, 2, 2, 3 | 3, 2, 2, 2 | refuted: a guard's own branches are not counted |
| `paths/match-irrefutable-forms` | 2 each | `2 \| _` 3, `_ as y` 3 | refuted: only a bare capture is irrefutable |
| `paths/async-forms` | 2 each | 2 each | survived |
| `paths/degenerate-bodies` | 0, 0, 0, 1, 1, 1 | the same | survived |
| `paths/comprehension-as-loop` | each pair equal | 3/3, 4/4, 2/2 | survived |

**Components** (the model; `components.ts`): statements are joined by a
local, an attribute of `self`, an output, or an earlier exit; a global joins
nothing.

| case | predicts | gives | |
| --- | --- | --- | --- |
| `components/walrus-in-comprehension` | one component, 2 | 3 | refuted: a walrus target in a comprehension is no local |
| `components/caught-raise-governs` | 7, as `without` | 10 | refuted: a caught `raise` governs what follows |
| `components/global-state` | 4 | 5 | survived, a global joins nothing; but the `global` statement scores a path of its own |
| `components/self-and-outputs` | 2 + 2, 2 components, 1 | the same | survived |

**Names** (the model: what a part names directly; `Part`: by scope,
through imports and re-exports; the plan: the checker's names differ only
through types and by the ruled subclass edge).

| case | predicts | gives | |
| --- | --- | --- | --- |
| `names/through-types` | the members reached | the classes only, and nothing for a bound | refuted: known, the checker's 44 edges; also `T: Engine` names nothing |
| `names/string-annotations` | `Model`, three times | once, for the bare one | refuted: a quoted annotation names nothing; not a type edge, so the plan's criterion 2 does not cover it |
| `names/star-import` | `helper`, `LIMIT` | nothing | refuted |
| `names/inheritance` | `C.greet` (by the MRO) | `A.greet` | refuted: bases searched depth-first |
| `names/imports-and-aliases` | each definition | the same | survived |
| `names/scope-corners` | {}, {value}, {x} | the same | survived |
| `names/unreachable-code` | `LIMIT`, each | the same | survived, by scope (unit 007); there an attribute is named only through a module or a class, never a value's type (`parts.test.ts`) |

**Parts** (the model: a part is a function or method, a class the sum of its
methods; `Part`: a nested function belongs to its enclosing part).
`parts/odd-definitions`: refuted only in that `made` scores 2, not 3, for its
local class's method; nested classes, conditional definitions, a property's
getter and setter and overloads are parts as predicted, several under one
qualname, which `compare` will have to tell apart.

**Test code by name** (the model, and the owner's rulings 2026-12-07 quoted
there). `test-code/by-name`: survived by the rule's letter, every name the
rule lists excluded and nothing judged by imports; refuted by its intent,
"test code is no part", since `tests/helpers.py` scores.

**The properties** (the brief: a split lowers the score, a merge of parts
that share nothing never does, a concern moved whole leaves it; the model: the
split gains from 3 by 3, or 2 by 2 by 2).

| pair | predicts | gives | |
| --- | --- | --- | --- |
| `properties/split-2x2x2` | after < before | 7 < 8 | survived (the composer is given values) |
| `properties/split-natural-3x3` | after < before | 9 = 9 | refuted: a composer that calls its parts pays a name per part; the model now claims the gain from 3 × 4 and records 3 × 3 as even |
| `properties/merge-shared-name` | after >= before | 7 = 7 | survived since names count per component; refuted at 6 < 7 while they counted once per part |
| `properties/move-into-a-namer` | after = before | 7 = 7 | survived, the same; refuted at 6 < 7 before |

**The checker** (the plan, after unit 001: `checkPackage` reports what the
CLI reports). Every case is compared. Refuted by `checker/excluded-file`
only: `checkPackage` checks a module its configuration excludes (a todo test).
Survived: the rest, including `checker/error-kinds`, `checker/mode-strict`
and `-basic`, `checker/platform`, `checker/syntax-error` and
`regression/non-ascii-positions`. The range's end is not compared, since
`Diagnostic` does not carry it.

**Parity** (the plan's criteria 1 and 2): untested here; unit 005 diffs the
two scorers over every case.

## Prior weaknesses

Each kept as a case: in `regression/`, or where a falsification case shows
it, there.

| weakness | where found | fixed | case |
| --- | --- | --- | --- |
| a parameter named like a definition named it | the prototype (`SyncPerformer` 54 for `gives`) | `1e347cb`, names by scope | `regression/parameter-named-like-definition` |
| names counted transitively | the prototype | `1e347cb` | `regression/transitive-names` |
| a class scored as one part | the prototype | `1e347cb` | `regression/class-as-one-part` |
| `(1 + branches) × (1 + exits)` moved with a guard | unit 004's move test | `8a9ba8b`, paths | `regression/guard-moved-whole` |
| a 2 by 2 split does not gain | unit 004 | by design: the split case is 3 by 3 | `regression/split-2x2` |
| a guard one case wherever it stands | review of unit 002 | `c774170` | `regression/guard-weighed-by-paths` |
| writes weighed on every path | unit 006 | `7b64c74` | `regression/writes-on-their-paths` |
| `continue`/`break` as continuing | unit 006 | `7b64c74` | `regression/continue-and-break-leave` |
| a comprehension unlike its loop | unit 007 | `b7cab00` | `paths/comprehension-as-loop` |
| a loop as taken-or-not (`Pump.take` 296) | review of unit 007 | `6abdb8f` | `regression/loop-is-its-body` |
| a split return display counted per element | unit 002 | `7fb5a1f` | `regression/return-display-counted-once` |
| a nested function's cases count nowhere | the todo entry | open | `regression/nested-function-cases`, `parts/odd-definitions` |
| test support scored; then test code judged by imports | units 043-046 of `python/` | `f41aa37`; struck `ebd1ab3` | `test-code/by-name` |
| a subclass's reassignment named the subclass | the spikes | ruled 2026-12-07; the TypeScript | `regression/subclass-reassignment` |
| attributes of typed values unnamed | the spikes | the TypeScript (unit 002) | `names/through-types` |
| a configured exclusion still checked | unit 001 | open | `checker/excluded-file` |
| definitions with several locations | the spike | unit 002 | `regression/several-declarations` |
| UTF-16 against UTF-8 columns | untested | | `regression/non-ascii-positions` |
| names lost in code the checker judges unreachable | unit 005 | unit 007, by scope | `names/unreachable-code`, `regression/several-declarations` |
| `KeyError` on dead code after `return ()` | unit 003 | open | `regression/dead-code-after-empty-return` |
