# integrated-python: do the front-runners compose into one Python core?

## Answer

**They compose. Every front-runner survives in one core, [`tea.py`][tea], with
no conflict between any two of them, and the declared-children combinator,
[`declared.py`][decl], ports to constructor tags over the public surface only.
Four results run against what the ledger expected:**

1. **The core is over 200 lines however it is counted: 313 formatted lines,
   239 non-blank non-comment** (25 of them docstrings). The combinator is
   151 and 120. LINE_BUDGET's "a complete core, counted under each rule" now
   exists for Python, and neither single-number rule holds at 200.
2. **pyright infers a program's message type from where messages are
   produced, not from `update`'s parameter.** A message that no command or
   subscription routes, such as one dispatched only from outside, is dropped
   from the inferred union; with none routed it is `Never`. This is in the
   core's `Program`, not only in the combinator (I6, and the probe in
   Reproduce). The keyed list and program 2 need a variable annotation, so T3
   ("rarely needs annotations") holds only for programs whose every message is
   routed.
3. **The constructor-tag envelope rule ("payload in `value`") does not exist
   in Python.** The core calls the constructor positionally, so a routed
   message's field may have any name (`Stepped(step)`, `Counter(msg)`). A
   keyed route is `at(Row, id)`, which builds `Row(id, payload)`; the
   combinator reads the two back positionally with `dataclasses.fields`.
4. **The node-brand hole exists in Python too**, contrary to NODE_BRAND's "Python
   does not have the hole": `Batch((Keydown(),))` passes as any command
   because the core's own node classes are public and untyped inside (A5).
   At runtime it fail-stops with `LookupError: no interpreter for Keydown`.

## The build

    cd spikes/integrated-python && uv sync
    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q
    # 0 errors; All checks passed; 12 files already formatted; 24 passed
    uv run python mutate.py   # each of 7 guards removed in turn: each fails 1 to 3 tests

| Front-runner | Where | Changed to fit? |
|---|---|---|
| Constructor tag | `into(Stepped, cmd)`; keyed `into(at(Row, id), cmd)` | `at()` added: Python's counterpart of a template with an id. It is a frozen dataclass, so it compares, hashes and pickles |
| Request and route | `Loop._reconcile`: key is `(route, leaf)`, the frozen value | no |
| Leaf phantom | `CmdLeaf[R, D]` with `reply_witness` | a command with no reply is `CmdLeaf[Never, ...]` (`Draw`), which needs no route |
| Fail-stop, recorded error | `Loop._drain`'s `except`, `Loop.__exit__` | no |
| Synchronous drain | `Loop.dispatch` | no |
| Cancel functions, late replies dropped | `_perform_one`, `_start`, `stop` | no |
| Declared children | `declared.py` | yes, see below |
| Subscription owns resource; draw command | `adapters.gpu_owner`, `program2.py` | no |

The loop is [`../python-loop/tea.py`][pl] retyped with the
[`python-types`][pt] surface (`Cmd[M, L]`, contravariant `Handlers[C]`);
nothing was imported from either. `Loop(...)` starts in its constructor.

## Declared children over constructor tags

The declaration is per child, by the message class that routes it:

```python
COUNTER = child(Counter, counter)  # Child[CounterModel, Counter, RandomInt, Keydown]
panel = parent(
    (None, NONE), COUNTER, update=panel_update, subscriptions=panel_subscriptions
)
ROWS = by_id(Row, counter, row_ids)  # Rows[CounterModel, Row, RandomInt, Keydown]
```

- **Does it derive the parent's message type?** Yes, by a route Python has
  and TypeScript's port did not need: the union of each child's constructor
  and the own messages, solved from `*children` (`panel` is
  `Program[Kept[None], Reset | Counter, RandomInt, Keydown]`, `assert_type` in
  [`type_checks.py`][tc]). Not by name: Python has no mapped types, so the user
  writes one message class per child, which constructor tags require anyway.
  The own messages are subject to result 2.
- **Does it write every route?** Yes. `decl.app`'s command equals
  `into(Panel, into(Counter, into(Stepped, RandomInt(1, 10))))`, the value a
  hand-written parent returns, and both pickle (`program1_test.py`). Equality
  needed the combinator to drop `NONE` from its batches and unwrap a lone
  node (`_all`): the core's `batch` does not normalize, so `batch(NONE, NONE)
  != NONE` (mutant `no-normalize`).
- **The parent's model** is `Kept[Own]`: `own`, and each child's model keyed by
  its constructor class, so a model holds classes, as commands already do, and
  no declaration object. Reads are typed through the declaration,
  `model.get(COUNTER)` is `CounterModel`, and a reset is
  `model.set(COUNTER, counter.init[0])`.
- **Errors**, full text from Reproduce:

  ```
  I3 misspelt child:  "COUNTR" is not a known attribute of module "program1_declared"
  I4 wrong message:   "Left" is not assignable to "Panel"
  I5 wrong ctor:      Type parameter "Msg@Program" is invariant, but "Stepped | KeyPressed" is not the same as "Key"
  I7 wrong key type:  "tuple[str, ...]" is not assignable to "Iterable[int]"   (5 lines)
  ```

  I3 and I4 are one line. I5 lands on the child program rather than on the
  constructor that is wrong. Accepted though wrong: reading a child the
  parent does not have (`Kept` does not record its children, so
  `panel_model.get(ROWS)` raises `KeyError`, A1); an own message class equal
  to a child's constructor (the child wins at runtime, A2). Both are the
  TypeScript port's `NoClash` gap, which Python's types cannot close.
- **A keyed list** ([`program1_declared.py`][p1d]): `Row(id, msg)`, a
  `row_ids(own)` function that must be annotated (a lambda's parameter is not
  inferred, since `Own` is not yet solved), and rows start and drop as the own
  state lists them, each with its own `Keydown` listener.

## Fail-stop: where each error surfaces

From `tea_test.py::DescribeFailStop` and `program2_test.py`:

| Throw from | Surfaces at | Instance after |
|---|---|---|
| `update` | the `dispatch` call (here, `Keyboard.press`), and again at `__exit__` | stopped; model is the last good value; sources torn down; later dispatches dropped |
| a handler | the same | stopped; model has already advanced (the message that issued the command was applied) |
| `update`, inside a reply the adapter made in its own `try` | caught by the adapter; its fallback reply is dropped; raised again at `__exit__` | stopped, model unchanged, `loop.error` is the `Bug` |

The third case only arises for a reply made outside a drain. A synchronous
reply inside a drain only enqueues, so `update` runs in the core's stack, not
the adapter's.

## The owned resource

- Destroyed on `stop` (`it_destroys_the_device_on_stop`), on fail-stop
  (`it_destroys_the_device_on_fail_stop`, a throw from `update`), and when
  the device arrives after stop. The core needed nothing new: fail-stop calls
  `stop`, which calls the source's stop function.
- One draw per frame message: two ticks with two `Hue` messages between them
  give two draws.
- **The link from draw to device is only a name.** A program that emits
  `Draw("nowhere", ...)` and never lists `Device` type-checks (A3) and its
  draws are dropped. The handler set and the source come from one
  `gpu_owner()` call, but T2 sees them as two independent requirements.

## Decisions with no front-runner that the build had to answer

- **Node brand:** the build took the optional brand by default and found the
  hole is not TypeScript-only (result 4). Closing it in Python is cheap:
  make `Batch` and `Into` private, so that only `batch`, `into` and `NONE` make
  nodes. That is a convention, as `Handlers({})` is, not a brand.
- **Reserved node names:** moot. Routing is by class, so no user leaf can be
  read as `Batch` or `Into`.
- **Stale child replies:** no instance. A late reply to a removed row is
  dropped (`it_drops_a_late_reply_to_a_removed_row`). A reused id would
  receive the old row's reply; the keyed list avoids it by never reusing ids
  (`ListOwn.next`). Not tested with reuse.
- **Python handle:** start in the constructor, as the loop spike did.

## Reproduce

```sh
cd spikes/integrated-python && uv sync
uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q
uv run python mutate.py
# Expected-error texts: strip the ignores and re-check.
sed 's/  # pyright: ignore\[[A-Za-z, ]*\]//' type_checks.py > noexpect_tmp.py
uv run pyright noexpect_tmp.py; mv noexpect_tmp.py trash/
# Line counts: every formatted line, then non-blank non-comment.
for f in tea.py declared.py; do uv run ruff format --stdin-filename x.py < $f | wc -l
  uv run ruff format --stdin-filename x.py < $f | grep -v '^\s*$' | grep -vc '^\s*#'; done
```

Result 2's probe for the core alone: `Program(init=(0, NONE), update=update,
subscriptions=lambda m: NONE)` with `def update(msg: Inc, model: int)` reveals
`Program[int, Never, Never, Never]`.

## What I would change in the spec

- **Q1 (LINE_BUDGET):** a complete typed Python core is 313/239. If the
  budget is to stay one number, it is not 200 for Python under either rule;
  per-language is the candidate this evidence supports.
- **T3:** add "a message type that no command or subscription routes must be
  annotated" for Python, or the Python `Program` takes `Msg` explicitly.
- **F2, constructor tag:** the `value` rule is TypeScript-only; in Python the
  constructor is called positionally.
- **NODE_BRAND:** strike "Python does not have the hole"; the fix in Python
  is privacy of the raw node classes.
- **CHILD_ROUTING_DECLARATION:** the front-runner holds over constructor
  tags in Python, with the parent's message type derived from the
  constructors, and with A1 and A2 as its accepted mistakes.

## Not tested

- A throw from `observe`, `render` or a source's start (the same `except`
  covers them; the loop spike tested a failing start). The thread guard is
  carried over and untested here.
- Device loss and re-acquisition; buffers; IndexedDB; asyncio adapters;
  mypy; error texts in an editor.
- Reused ids under no-instance, and an instance counter.
- A reset by `model.set` drops the child's `init` command, as in the
  TypeScript port; no test.

[tea]: tea.py
[decl]: declared.py
[tc]: type_checks.py
[p1d]: program1_declared.py
[pl]: ../python-loop/tea.py
[pt]: ../python-types/src/tea_spike/core.py
