# python-types: which typing guarantees survive in Python

## Answer

**Under pyright strict, T1, T2 and T3 all hold, in all three shapes, by the
same mechanism.** Under mypy strict, T3 fails outright and the first-order
shape fails as well. Python makes D1 smaller, though not all the way to
nothing:

- **The types do not depend on D1 in Python.** Every shape has the same type,
  `Cmd[M, L]`, in which routing changes `M` and never touches `L`. T2 comes
  from contravariance (`Handlers[C]`) rather than from a mapped type, so
  nothing digs leaves out of nested wrappers, and the core is the same
  ([`core.py`]) for all three shapes.
- **Constructor as tag gives equality (Q2), serializability (pickle) and simple
  types together.** It also gives a match pattern for free, since the tag is the
  message's class. It gives up four things:
  1. Static enforcement under pyright. A lambda type-checks, and `into` rejects
     it only at runtime.
  2. Serialization that does not go through pickle. To JSON, or to a
     TypeScript peer, a class reference is not data unless you keep a
     name-to-class registry.
  3. Computed mappers. A reply that should become one of several messages is
     decoded in `update`.
  4. Free routing names. Each route needs a one-field message class.
- **Elm-style with named module-level functions is equally comparable and
  picklable.** Python pickles functions by qualified name. So the Elm branch's
  "loses serialization" cost in this language is only the cost of a lambda or
  a closure, and its only remaining difference from constructor-as-tag is that
  it accepts any callable.

Evidence against the plan: the "first-order" branch is the worst fit for
Python. It needs a `LiteralString` bound and hand-declared variance to work in
pyright at all, and mypy can neither keep its literals nor narrow on them.

## Layout

- [`core.py`]: `Cmd`/`Sub` (phantom, covariant), `CmdLeaf[R, D]`/`SubLeaf`,
  `Batch`/`NONE`/`batch`, `Handlers[C]`/`Sources[S]` (contravariant,
  combined with `|`), `handler()`/`source()`, `Program`, `run` (declared), and
  `perform` (a synchronous test interpreter).
- [`keyboard.py`], [`random_int.py`]: two adapters.
  `class RandomInt(CmdLeaf[int, "RandomInt"])` makes the value itself a
  `Cmd[int, RandomInt]`, which carries the reply type on the leaf
  (hypothesis 4) and needs no `cmd()` lift.
- Program 1 (counter < panel < app; "R" issues `RandomInt` with a reply), once
  per shape: [`first_order.py`] (`tag("Step", c)` into the `Tagged(type,
  value)` envelope), [`elm_style.py`] (`map(f, c)`), [`ctor_tag.py`]
  (`into(Stepped, c)`).
- [`tests/type_checks.py`]: inference assertions and expected errors P1 to P9.
  [`tests/test_values.py`]: Q2, D2 and pickling.

## Per shape: T1, T2, T3 (pyright 1.1.414, strict, Python 3.13)

| | First-order | Elm-style | Constructor as tag |
|-|-|-|-|
| T1 | holds | holds | holds |
| T2 | holds | holds | holds |
| T3 | holds, with two hacks in the core | holds | holds; lambdas pass the checker |

**T3.** No shape needs an annotation beyond the parameter types of `update`
and `subscriptions`. `Program(init=..., update=..., subscriptions=...)` infers
`Program[AppModel, AppMsg, RandomInt, Keydown]` at every level through two
routing levels and a `batch` (`assert_type` in [`tests/type_checks.py`]). Unlike
TypeScript (first-order finding 1), no curried `program<Model, Msg>()` helper
is needed, because a Python tuple return is a tuple. The first-order shape
needed two hacks in the core:

- `tag[K: LiteralString]`. With `K: str`, pyright infers `Tagged[str, int]`
  and no message union matches.
- Declared covariance on `Tagged`. Python 3.13 gives every dataclass and
  `NamedTuple` a `__replace__`, so a PEP 695 type parameter is inferred
  **invariant**, and a nested literal
  `Tagged("Panel", Tagged("Counter", Tagged("Key", k)))` is rejected. Run
  `uv run pyright probes/dataclass_variance.py`: it is clean with
  `--pythonversion 3.12` and fails on 3.13. The same trap catches any user
  message type that is generic.

**T1.** Strict mode turns on `reportMatchNotExhaustive`, and it points at the
`match` with the missing variant named. That is better than TypeScript's E3:

```
P4: Cases within match statement do not exhaustively handle all values
      Unhandled type: "Stepped"
```

Passing that `update` to `Program` adds a second, noisier error. In it, `Msg`
has been solved from `subscriptions` as `KeyPressed`, which misleads:
`"None" is not assignable to "tuple[CounterModel, Cmd[KeyPressed, Never]]"`.

**T2, contravariance.** `Handlers[C]` exposes `perform(cmd: C, ...)`, so a set
typed for a narrower union than the program emits is rejected at `run`, with
the missing member on the last line:

```
P1: "Handlers[Beep]" is not assignable to "Handlers[RandomInt]"
      Type parameter "C@Handlers" is contravariant, but "Beep" is not a supertype of "RandomInt"
P2: "Handlers[RandomInt]" is not assignable to "Handlers[RandomInt | Beep]"
      Type parameter "C@Handlers" is contravariant, but "RandomInt" is not a supertype of "RandomInt | Beep"
        Type "RandomInt | Beep" is not assignable to type "RandomInt"
          "Beep" is not assignable to "RandomInt"
```

**F10.** `random_int.handlers | beep_handlers` is `Handlers[RandomInt | Beep]`.
The table is keyed by class, so two adapters cannot collide on a `type`
string, which was an open risk in TypeScript. `|` asserts that the keys are
disjoint.

Two holes were found:

- **A wrong reply type passed until the leaf's reply type was made
  invariant.** With a covariant `R`, `handler(RandomInt, bad)`, where `bad`
  replies `str`, solved `R = int | str` and was accepted. `CmdLeaf` now uses
  `R` in both positions (`reply_witness`), and the error reads (P3):
  `Type "(cmd: RandomInt, reply: Reply[str]) -> None" is not assignable to type "(RandomInt, Reply[int]) -> ..." ... "str" is not assignable to "int"`.
- **The raw `Handlers({})` constructor can claim any set** (`p1_forged_handler_set`
  type-checks). Only `handler()` should be public. TypeScript's "weak phantom"
  hole does not exist here: `Cmd` is nominal, so a bare `Keydown()` is not a
  `Cmd` (P8: `"Keydown" is not assignable to "Cmd[Key, Keydown]"`).

**Routing mistakes.** Forgetting to route (P6) and a typo in a tag (P7) both
end on the exact mismatch. The P7 text:
`Type parameter "K@Tagged" is invariant, but "Literal['Countr']" is not the same as "Literal['Counter']"`.
P7 says "invariant" even though `Tagged` declares `K` covariant; it is
pyright's wording for the literal mismatch. Routing into the wrong class (P5)
reports against the *last* overload, the `Sub` one, although the user passed a
`Cmd`:
`"Cmd[Stepped | KeyPressed, RandomInt]" is not assignable to "Sub[PanelMsg, L@into]"`.
Separate `into` and `into_sub` functions would remove that noise.

**Constructor as tag, statically.** A protocol that only classes satisfy
(`__call__` plus `mro`, `__bases__` or `__subclasses__`) rejects functions and
lambdas in both checkers. In pyright, though, it solves `into(Stepped, 3)` to
`Any`, so `M` is lost. mypy solves it correctly and also rejects a wrong
reply type and a two-argument class (`probes/class_only_protocol.py`). The
spike therefore types `ctor` as `Callable[[R], M]` and asserts
`isinstance(ctor, type)` at runtime (`test_ctor_rejects_lambda_at_runtime`).

## mypy (2.4.1, strict)

`uv run mypy src tests --disable-error-code no-untyped-def`:

- **T3 fails.** Strict mypy requires a return annotation on every function, so
  each `update` and `subscriptions` must name its leaf set:
  `-> tuple[Model, Cmd[Msg, RandomInt]]`. Left unannotated, they become
  `Program[AppModel, Any, Any, Any]`, and with that **T2 silently switches
  off**: P1 and P2 are not reported.
- **The first-order shape fails.** mypy widens `tag("Step", ...)` to
  `Tagged[str, Any]`, and inside `case Tagged("Step", step)` it leaves `step`
  as `Key | int`.
  Its "Missing return statement" on P7 is a false positive from that failed
  narrowing.
- **It agrees with pyright only on P3** (the wrong reply type) **and P8** (a
  `Sub` used as a `Cmd`). It misses P6 (forgot to route), because the child's
  `update` is `Any`.

A Python port has to name its checker. Pyright strict is the one under which
the spec's T3 is true.

## Q2 and D2: is frozen-dataclass `==`/`hash` enough?

For program 1, yes, with no key function, in every shape:
`app.update(...)` equals a hand-written route two levels deep, a wrong
payload compares unequal, and a no-op at any depth equals `NONE`.
Subscriptions from two different models land in one set entry. Every value
survives a pickle round trip, Elm-style named mappers included. A lambda
mapper breaks equality and does not pickle.

Field types that break identity (`tests/test_values.py`):

- **`list` or `dict` field**: `==` works (Q2 is fine), but `hash` raises
  `TypeError: unhashable`. A runtime that diffs subscriptions by set or dict
  must require hashable fields, such as `tuple` or `frozenset`, and fail
  loudly otherwise.
- **NaN**: `Watch(nan) != Watch(nan)`, *even for the same object*. In Python
  3.13 a dataclass's `__eq__` compares field by field and lost the `is`
  shortcut that tuple comparison has (`(nan,) == (nan,)` is still `True`). So
  a subscription that holds a NaN would restart on every reconcile.
- **Numeric tower**: `Watch(1) == Watch(1.0) == Watch(True)`, and they hash
  equal, so they count as one subscription. That is harmless unless a source
  dispatches on a field's runtime type.
- Classes differ even when their fields are equal (`Keydown() != Other()`), so
  identity never needs a `type` string.

## Spec sentences true only of TypeScript or JavaScript

| Sentence | For both languages |
|-|-|
| F2 "a discriminated union" | "a closed union of data types (tagged objects in TS, classes in Python)" |
| F7 "needs only the language and `queueMicrotask` ... a worker or in Node", "no DOM APIs" | "needs only the language's standard library and no event loop of its own; runs headless" |
| T2 "a compile error" (also acceptance "type-check", "fails to compile") | "a type-check error under the named checker (tsc strict; pyright strict)" |
| T3 "No `any`" / "rarely needs annotations" | "No `any`/`Any`", and true in Python only under pyright, not mypy |
| Acceptance "no function appears in any ... command" | ambiguous in Python, where a class is callable. "No closure or lambda; only module-level named values" |
| D1 first-order "comparable and serializable" | Python also gives this to module-level functions and classes (pickle). The distinction is "serializable without a shared codebase" |
| P1/P2 `@bukzor/tea-<name>`, "peer dependency", "bundle" | npm notions. Python: `bukzor-tea-<name>` distributions, extras, and no bundle criterion |
| P4 "Standard Schema"; P5, P6, A.3 Effect | TS ecosystem; Python has no Effect counterpart to name (unexamined) |
| Acceptance programs 2 and 3 (WebGPU, IndexedDB), "Node with no DOM shim" | browser-only. A Python port needs substitute programs |
| A.1 `Handlers` as an object keyed by `type` | Python keys by class and combines with `\|` |

## One design for both languages

The design that is idiomatic in both is **nominal tags**. Each message variant
and each adapter leaf is a named, exported value. Handler sets are built with
`handler(Tag, fn)` and combined by a function.

What TypeScript gives up is **string-keyed structural identity**: handler sets
as object literals keyed by `type`, which use mapped types, and anonymous
`{type, value}` messages. The costs:

- One exported tag per message variant, the boilerplate Python already pays in
  classes.
- T2 errors become variance errors ("`Beep` is not assignable to
  `RandomInt`") rather than the sharper "Property 'random/int' is missing".
- Commands stay structured-clone serializable in TS only if the tag is data at
  runtime. That is what [constructor tags] tests.

The reverse choice, string tags in both languages, costs TypeScript nothing
but costs Python more: a `LiteralString` bound, hand-declared variance, the
envelope `Tagged(...)` instead of classes in `match`, and pyright only.

## What I would change in the spec

- Name the checker in T2 and T3 (pyright strict for Python), and say "type
  check" rather than "compile".
- D1: for Python, choose constructor as tag. Its open question is only whether
  TypeScript can match it.
- D2: "structural equality" becomes "the value's `==` and `hash`; subscription
  fields must be hashable, and NaN is unsupported".
- Rewrite the acceptance test's "no function appears" as "no closure or
  lambda".

## Reproduce

```sh
cd spikes/python-types && uv sync
uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q
# 0 errors; 17 passed
# Full expected-error texts: strip the ignore comments and re-check.
mkdir -p trash/noexpect && sed 's/  # pyright: ignore\[[A-Za-z, ]*\]//' tests/type_checks.py > trash/noexpect/type_checks.py
uv run pyright trash/noexpect/type_checks.py
uv run mypy src tests --disable-error-code no-untyped-def          # 11 errors, discussed above
uv run pyright probes/class_only_protocol.py; uv run mypy probes/class_only_protocol.py
uv run pyright probes/dataclass_variance.py; uv run pyright --pythonversion 3.12 probes/dataclass_variance.py
```

## Not tested

- The runtime: `run` is declared, not implemented (that is [python loop]).
- basedpyright, pyrefly, ty. Also error readability in an editor hover.
- Large unions, deep nesting, and check time.
- Pickle across processes. Only an in-process round trip was tested, although
  pickle-by-name needs only the same importable code.
- Programs 2 and 3, and anything Effect-like.

[`core.py`]: src/tea_spike/core.py
[`keyboard.py`]: src/tea_spike/keyboard.py
[`random_int.py`]: src/tea_spike/random_int.py
[`first_order.py`]: src/tea_spike/first_order.py
[`elm_style.py`]: src/tea_spike/elm_style.py
[`ctor_tag.py`]: src/tea_spike/ctor_tag.py
[`tests/type_checks.py`]: tests/type_checks.py
[`tests/test_values.py`]: tests/test_values.py
[constructor tags]: ../constructor-tags/
[python loop]: ../python-loop/
