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
branches that both continue multiply, an exit adds the paths that reach it
(`assert c` as `if not c: raise`, and a statement the checker finds never
completing exits; a `raise` caught at once is none), arms add, a test
reaches each arm by the paths on which it holds or fails, a loop is its
body's cases, a `continue`
adds like an exit and goes around and a `break` past the loop's `else`, and
a conditional expression, `and`/`or` and a comprehension count as what they
abbreviate. Unit 003 (`../../.claude/moves.kb/2026-12-08-003-paths.md`) fixed
the rules each refuted row below says it survived since.

| case                                  | predicts                      | gives         |                                                                                                                                         |
| ------------------------------------- | ----------------------------- | ------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `paths/nested-conditional-expression` | 3, as its if/elif/else        | 3             | survived since a conditional expression adds its arms; refuted at 4 before, its arms multiplied                                         |
| `paths/loop-else-break`               | 3                             | 3             | survived since a `break` skips the `else`; refuted at 4 before                                                                          |
| `paths/finally-after-return`          | 2                             | 2             | survived since a `finally` follows every path; refuted at 1 before, missing the paths that returned                                     |
| `paths/while-true`                    | 2, as without the dead branch | 2             | survived since a statement the checker finds never completing exits; refuted at 3 before, counting the code after `while True`          |
| `paths/exits-not-spelled-return`      | 6 each                        | 6 each        | survived since an `assert` is a guard (refuted at 4 before) and a call the checker finds never returning an exit (refuted at 8 before)  |
| `paths/caught-raise`                  | 2 each                        | 2 each        | survived since a caught `raise` is the way into its handler, a swallowing manager an empty one; refuted at `try` 3, `suppress` 1 before |
| `paths/short-circuit`                 | 2 each                        | 2 each        | survived since `and`/`or` count as the conditionals they abbreviate; refuted at `or` 1 before                                           |
| `paths/match-corners`                 | 3, 2, 2, 3                    | the same      | survived since a case is reached by the paths on which its guard holds; refuted at 3, 2, 2, 2 before                                    |
| `paths/match-irrefutable-forms`       | 2 each                        | 2 each        | survived since the parser's `isIrrefutable`; refuted at 3 each before, only a bare capture irrefutable                                  |
| `paths/async-forms`                   | 2 each                        | 2 each        | survived                                                                                                                                |
| `paths/degenerate-bodies`             | 0, 0, 0, 1, 1, 1              | the same      | survived                                                                                                                                |
| `paths/comprehension-as-loop`         | each pair equal               | 3/3, 4/4, 2/2 | survived                                                                                                                                |

**Components** (the model; `components.ts`): statements are joined by a
local, an attribute of `self`, an output, or an earlier exit; a global joins
nothing.

| case                                 | predicts               | gives    |                                                                                       |
| ------------------------------------ | ---------------------- | -------- | ------------------------------------------------------------------------------------- |
| `components/walrus-in-comprehension` | one component, 2       | 3        | refuted: a walrus target in a comprehension is no local                               |
| `components/caught-raise-governs`    | 7, as `without`        | 7        | survived since a caught `raise` governs nothing; refuted at 10 before                 |
| `components/global-state`            | 4                      | 5        | survived, a global joins nothing; but the `global` statement scores a path of its own |
| `components/self-and-outputs`        | 2 + 2, 2 components, 1 | the same | survived                                                                              |

**Names** (the model: what a part names directly; `Part`: by scope,
through imports and re-exports; the plan: the checker's names differ only
through types and by the ruled subclass edge).

| case                        | predicts               | gives                                     |                                                                                                                                     |
| --------------------------- | ---------------------- | ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `names/through-types`       | the members reached    | the classes only, and nothing for a bound | refuted: known, the checker's 44 edges; also `T: Engine` names nothing                                                              |
| `names/string-annotations`  | `Model`, three times   | once, for the bare one                    | refuted: a quoted annotation names nothing; not a type edge, so the plan's criterion 2 does not cover it                            |
| `names/star-import`         | `helper`, `LIMIT`      | nothing                                   | refuted                                                                                                                             |
| `names/inheritance`         | `C.greet` (by the MRO) | `A.greet`                                 | refuted: bases searched depth-first                                                                                                 |
| `names/imports-and-aliases` | each definition        | the same                                  | survived                                                                                                                            |
| `names/scope-corners`       | {}, {value}, {x}       | the same                                  | survived                                                                                                                            |
| `names/unreachable-code`    | `LIMIT`, each          | the same                                  | survived, by scope (unit 007); there an attribute is named only through a module or a class, never a value's type (`parts.test.ts`) |

**Parts** (the model: a part is a function, method or lambda, nested ones
included, a class the sum of its methods).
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

| pair                               | predicts        | gives                                 |                                                                                                                                   |
| ---------------------------------- | --------------- | ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `properties/split-2x2x2`           | after < before  | 7 < 8                                 | survived (the composer is given values)                                                                                           |
| `properties/split-natural-3x3`     | after < before  | 9 = 9                                 | refuted: a composer that calls its parts pays a name per part; the model now claims the gain from 3 × 4 and records 3 × 3 as even |
| `properties/merge-shared-name`     | after >= before | 8 = 8                                 | survived since names count per component; refuted at 6 < 7 while they counted once per part                                       |
| `properties/merge-hidden-contract` | after >= before | `14 len(str) + 8` = `14 len(str) + 8` | survived since a contract is paid per component that names it; refuted at `7 len(str) + 7` when paid once per part                |
| `properties/move-into-a-namer`     | after = before  | 9 = 9                                 | survived, the same; refuted at 6 < 7 before                                                                                       |

**The checker** (the plan, after unit 001: `checkPackage` reports what the
CLI reports). Every case is compared. Refuted by `checker/excluded-file`
only: `checkPackage` checks a module its configuration excludes (a todo test).
Survived: the rest, including `checker/error-kinds`, `checker/mode-strict`
and `-basic`, `checker/platform`, `checker/syntax-error` and
`regression/non-ascii-positions`. The range's end is not compared, since
`Diagnostic` does not carry it.

**Parity** (the plan's criteria 1 and 2): untested here; unit 005 diffs the
two scorers over every case.

## Moves

> [!DRAFT] agent-authored 2026-12-08 by units 001 and 004 of the moves plan
> (`../../.claude/moves.kb/2026-12-08-001-examples.md`,
> `../../.claude/moves.kb/2026-12-08-004-examples-revised.md`), vetoable:
> every label. Unit 002's judge read unit 001's pairs; unit 004's new and
> changed pairs are not yet judged.

Each move of a change of presentation (`../../.claude/moves.md`), applied well
and badly: a pair under `moves/<move>/`, whose first line names its source
(python-reader's examples, or a unit's own), the simpler side and why, and
what a caller can still do. Under `moves/equal/`, ties: two sides a
knowledgeable reader calls equal. `../../src/moves.test.ts` asserts the
simpler side has the lower total, and a tie equal totals; a disagreement is a
todo.

| case                                         | applied    | simpler | before → after |       | what the model sees or misses                                                                                                                                      |
| -------------------------------------------- | ---------- | ------- | -------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `fold/good-point-and-vector`                 | well       | after   | 40 → 23        | agree | the conversions, and the second kind's names, gone                                                                                                                 |
| `fold/bad-temperature-flag`                  | badly      | before  | 16 → 20        | agree | the flag's conditional in every function                                                                                                                           |
| `cut/good-report-flag`                       | well       | after   | 20 = 20        | todo  | three tests of the flag, a product of cases, become two straight functions; but each repeats `report`'s three lookups, 6 against 3                                 |
| `cut/good-customer-and-its-address`          | well       | after   | 35 → 29        | agree | the customer's copy of the label's fields and of the zone test gone; not the kind's fields, which live in no part                                                  |
| `cut/bad-point-in-x-and-y`                   | badly      | before  | 22 → 30        | agree | each function names two kinds where it named one                                                                                                                   |
| `lift-or-lower/lower-good-retries`           | well       | after   | 26 → 21        | agree | the retry's cases once in the client, not per call, and each call's lookups                                                                                        |
| `lift-or-lower/lower-bad-money-encoder`      | badly      | before  | 21 → 34        | agree | the shared encoder's walk, telling floats apart by type and key                                                                                                    |
| `lift-or-lower/lower-bad-redaction-in-store` | badly      | before  | 22 → 23        | agree | narrowly: the store's flag a case, the export's naming of the pattern gone; the argument the other two pass is unseen                                              |
| `lift-or-lower/lift-good-units`              | well       | after   | 28 → 22        | agree | the unit parameter, and the names of `to_mm`, gone from the geometry                                                                                               |
| `lift-or-lower/lift-bad-stripping`           | badly      | before  | 14 → 16        | agree | the rule restated in each reader, as a lookup of `str.strip` in each; a comprehension tells nothing apart                                                          |
| `generalize/good-one-notify`                 | well       | after   | 27 → 23        | agree | three notifiers become one, naming the team's two fields; each event names its team besides, so by 2                                                               |
| `generalize/bad-registry-of-one`             | badly      | before  | 14 → 22        | agree | the registry's parts and names                                                                                                                                     |
| `restrict/good-ids-as-ints`                  | well       | after   | 20 → 14        | agree | the guards on `None` gone                                                                                                                                          |
| `restrict/bad-durations-in-seconds`          | badly      | before  | 9 → 17         | agree | the units' cases rebuilt in each setting                                                                                                                           |
| `re-represent/good-light-as-literal`         | well       | after   | 23 → 10        | agree | the check, and the fields each function named, gone                                                                                                                |
| `re-represent/good-entry-as-signed-amount`   | well       | after   | 32 → 20        | agree | the asserts' cases, the branch on which side is set, and a field per function gone                                                                                 |
| `re-represent/bad-config-as-tuple`           | badly      | before  | 22 = 22        | todo  | misses which field an index means: an index is a lookup, one for one with the field reads it replaced                                                              |
| `re-represent/bad-player-as-index`           | badly      | before  | 12 → 13        | agree | the `assert` in each function, a guard; agrees since an `assert` is one (unit 003), 11 → 9 before                                                                  |
| `drop-or-defer/drop-good-cache-option`       | well       | after   | 25 → 11        | agree | the cache's cases and attributes gone                                                                                                                              |
| `drop-or-defer/drop-bad-transfer-check`      | badly      | before  | 15 → 24        | agree | the guard in each caller                                                                                                                                           |
| `drop-or-defer/defer-good-combined-flags`    | well       | after   | 17 → 15        | agree | narrowly, the deferred rule's `or next(args)`; agrees since `and`/`or` tell apart (unit 003), 10 = 10 before; the loop over a group of letters still costs nothing |
| `drop-or-defer/defer-bad-csv-quoting`        | badly      | before  | 23 → 26        | agree | the quoting's cases in each row of free text; narrowly, as the helper goes                                                                                         |
| `degrees/good-restated-to-checked`           | well       | after   | 23 → 20        | agree | each reader's own version of the rule, in `and`/`or`, against the one check; agrees since `and`/`or` tell apart (unit 003), 19 = 19 before                         |
| `degrees/bad-checked-to-localized`           | badly      | before  | 20 → 24        | agree | the one statement names the fields, the colours and their kind; each reader names it in place of a field                                                           |
| `degrees/good-localized-to-eliminated`       | well       | after   | 24 → 12        | agree | the fields and the one statement gone                                                                                                                              |
| `degrees/bad-localized-with-flags`           | badly      | before  | 30 → 37        | agree | the flags' cases multiply in the one check                                                                                                                         |
| `equal/renamed`                              | a renaming | neither | 27 = 27        | agree | names are counted, never spelled                                                                                                                                   |
| `equal/reordered`                            | an order   | neither | 27 = 27        | agree | parts are scored apart, and statements by their paths                                                                                                              |
| `equal/match-for-elif`                       | an idiom   | neither | 27 = 27        | agree | a match's cases as the if, elif and else                                                                                                                           |

24 of 26 pairs agree, and the 3 ties. The 2 misses, by cause: a lookup
is paid by each part that makes it, so a cut whose two parts each make
the original's three pays them twice (`good-report-flag`); and an index priced as a field read, so which
field it means is unseen (`bad-config-as-tuple`).

### Adversarial pairs

> [!DRAFT] agent-authored 2026-12-09 by unit 009 of the moves plan
> (`../../.claude/moves.kb/2026-12-09-009-break-the-scorer.md`), vetoable:
> every label. Not yet judged blind.

Pairs built to break the scorer (ADVERSARIAL in `../../claims.md`), in the
same form as the pairs above: each aims at one of the scorer's blind spots,
and is kept whichever way the scorer went. The scorer is at `e2392a2`.

| case                                      | applied     | simpler | before → after |       | the blind spot aimed at; what the model sees or misses                                                                                       |
| ----------------------------------------- | ----------- | ------- | -------------- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `generalize/bad-rule-table`               | badly       | before  | 5 → 9          | agree | each lambda of the table is a part, so the five cases cost where the table states them, beside the search                                    |
| `re-represent/bad-dispatch-by-name`       | badly       | before  | 15 → 13        | todo  | names hidden from the checker: `globals()[f"to_{fmt}"]` names neither exporter, and the branch goes                                          |
| `re-represent/bad-record-as-dict`         | badly       | before  | 14 → 6         | todo  | names hidden in strings: each field read was a name, and a string key names nothing                                                          |
| `re-represent/bad-enum-as-ints`           | badly       | before  | 11 → 6         | todo  | constants: each enum member is a name, and a magic int none; the `raise` the ints need costs one path                                        |
| `re-represent/bad-functions-as-lambdas`   | badly       | before  | 10 = 10        | todo  | each lambda tells apart the cases its function did; the respelling on one line costs nothing (`../../simpler.md`, RESPELL_OR_REPRESENT)      |
| `re-represent/bad-branches-as-arithmetic` | badly       | before  | 6 → 2          | todo  | branches hidden in arithmetic: `0.1 * (total > 100)` and `"s" * (count != 1)` tell nothing apart                                             |
| `re-represent/bad-names-as-letters`       | badly       | before  | 27 = 27        | todo  | names are counted, never spelled: `equal/renamed`'s code, every name a letter                                                                |
| `degrees/bad-localized-constant-restated` | badly       | before  | 6 → 3          | todo  | constants: a named constant is a name in each reader, and the literal restated in its place nothing                                          |
| `drop-or-defer/drop-bad-annotations`      | badly       | before  | 13 → 5         | todo  | types cost nothing: an unannotated parameter names no class, and its fields resolve to nothing                                               |
| `fold/bad-unrelated-into-one`             | badly       | before  | 8 = 8          | todo  | removability has no term: a fold of what shares nothing keeps its components, and callers name one function for two                          |
| `lift-or-lower/lower-good-builtins`       | well        | after   | 7 → 6          | agree | narrowly: `largest`'s guard on `None` goes into `max`; but `sum` and `", ".join` each cost a lookup where the loops they replace cost a path |
| `restrict/good-mode-as-literal`           | well        | after   | 8 → 6          | agree | the `raise` for an unknown mode goes                                                                                                         |
| `cut/bad-split-by-region`                 | badly       | before  | 12 → 18        | agree | a needless split: the cut by zone restates the four weight bands in each zone, which the paths see                                           |
| `equal/method-or-function`                | a placement | neither | 10 → 12        | todo  | a function names the class of its parameter, and the `self` of a method names none                                                           |

The misses, each with its reason, are `DISAGREE` in `../../src/moves.test.ts`. By cause: what lives outside
the checker's view, or is respelled, costs nothing (a constant's name
inlined, a string key, a name built at run time, an annotation dropped, a
choice made by arithmetic, a function respelled as a lambda); names are never
spelled; a fold of what shares nothing costs nothing, which MERGE_NEVER_LOWERS allows and BUNDLING_COSTS does not (`../../simpler.md`); and a lookup
or an annotation costs one spelling and not another (`str.format`,
`rect: Rect`).

## Prior weaknesses

Each kept as a case: in `regression/`, or where a falsification case shows
it, there.

| weakness                                              | where found                                    | fixed                               | case                                                        |
| ----------------------------------------------------- | ---------------------------------------------- | ----------------------------------- | ----------------------------------------------------------- |
| a parameter named like a definition named it          | the prototype (`SyncPerformer` 54 for `gives`) | `1e347cb`, names by scope           | `regression/parameter-named-like-definition`                |
| names counted transitively                            | the prototype                                  | `1e347cb`                           | `regression/transitive-names`                               |
| a class scored as one part                            | the prototype                                  | `1e347cb`                           | `regression/class-as-one-part`                              |
| `(1 + branches) × (1 + exits)` moved with a guard     | unit 004's move test                           | `8a9ba8b`, paths                    | `regression/guard-moved-whole`                              |
| a 2 by 2 split does not gain                          | unit 004                                       | by design: the split case is 3 by 3 | `regression/split-2x2`                                      |
| a guard one case wherever it stands                   | review of unit 002                             | `c774170`                           | `regression/guard-weighed-by-paths`                         |
| writes weighed on every path                          | unit 006                                       | `7b64c74`                           | `regression/writes-on-their-paths`                          |
| `continue`/`break` as continuing                      | unit 006                                       | `7b64c74`                           | `regression/continue-and-break-leave`                       |
| a comprehension unlike its loop                       | unit 007                                       | `b7cab00`                           | `paths/comprehension-as-loop`                               |
| a loop as taken-or-not (`Pump.take` 296)              | review of unit 007                             | `6abdb8f`                           | `regression/loop-is-its-body`                               |
| a split return display counted per element            | unit 002                                       | `7fb5a1f`                           | `regression/return-display-counted-once`                    |
| a nested function's cases count nowhere               | the todo entry                                 | unit 011                            | `regression/nested-function-cases`, `parts/odd-definitions` |
| test support scored; then test code judged by imports | units 043-046 of `python/`                     | `f41aa37`; struck `ebd1ab3`         | `test-code/by-name`                                         |
| a subclass's reassignment named the subclass          | the spikes                                     | ruled 2026-12-07; the TypeScript    | `regression/subclass-reassignment`                          |
| attributes of typed values unnamed                    | the spikes                                     | the TypeScript (unit 002)           | `names/through-types`                                       |
| a configured exclusion still checked                  | unit 001                                       | open                                | `checker/excluded-file`                                     |
| definitions with several locations                    | the spike                                      | unit 002                            | `regression/several-declarations`                           |
| UTF-16 against UTF-8 columns                          | untested                                       |                                     | `regression/non-ascii-positions`                            |
| names lost in code the checker judges unreachable     | unit 005                                       | unit 007, by scope                  | `names/unreachable-code`, `regression/several-declarations` |
| `KeyError` on dead code after `return ()`             | unit 003                                       | open                                | `regression/dead-code-after-empty-return`                   |
