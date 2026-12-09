# The spec in TypeScript

The Python binding of [the spec][spec], at commit `e049b06`, written again in
TypeScript to be read beside it. Read [the Python's README][python] for what
each module is: the layout is the same, module for module, and this README says
only where the TypeScript differs, and why.

## Layout

- `src/tea/core/`, `src/tea/derived/`, `src/tea/record/`, `src/tea/host/`:
  the Python's `tea/core/`, `tea/derived/`, `tea/record/` and `tea/host/`,
  module for module, each with one facade named for it (`core.ts`,
  `derived.ts`, `record.ts`, `host.ts`), which is for the rest of
  `src/tea/`: a module imports a lower layer's facade, and a test imports a
  layer's `fixtures.ts` and `testing.ts` by path, as no facade exports them.
- `src/tea/host/browsing.ts`: the browser's world, of any program, with no
  Python counterpart; `hosting.ts` exports it whole, `browsing`. A page hands its
  host these modules: `keyDowns`, the source of `KeyDown`, which gives each
  key-down not typed into an editable element and not pressed with Ctrl, Meta
  or Alt, and prevents the default of a key the page says has a command;
  `frames`, the source of `Frame`, one animation frame requested at a time
  while it is held; `CLOCK`, a sync module of `Read`, `performance.now()` in
  whole ms; and `drawing`, of `Show`.
- `src/tea/tea.ts`: what a program is written with, `import * as tea from
  "./tea/tea.ts"`; `src/tea/browser.ts`: a browser host's events; and `tea`'s
  facades for a host, `src/tea/hosting.ts`, and for a test or a tool,
  `src/tea/testing.ts`, with `testing.vocabulary`. Nothing outside `src/tea/`
  names a layer inside it.
- `src/ask.ts`, `src/canvas.ts`, `src/counter.ts`, `src/book.ts`, `src/web.ts`:
  the programs, and what the book causes.
- `src/traces.ts`: the traces under `spec/*/traces/`, each with the program it
  records, its monitor's name and its vocabulary.
- `page/`: the canvas in a browser, a host of its run with the browser's
  world, and its headless check. [Its README][page] is for the author of
  `my-own-shadertoy`.
- Each module's test is beside it, `x.test.ts` for `x.ts`.

Not here: `layering.py`'s check of the imports, that code outside `src/tea/` names only its facades among them.

## Checks

From `typescript/`:

    pnpm install
    pnpm check        # tsc --noEmit, strict, over src/ and page/
    pnpm test         # every test, among them the replay of each trace under spec/
    pnpm page         # serves the page and opens it (Chrome: WebGPU)
    pnpm page:check   # drives the page in headless Chromium

The traces are the Python's, read from `spec/` in the working tree and never
written here. `pnpm test` replays each against this binding's run of its
program, and names each record the run does not reproduce. It fails on a trace
under `spec/` that `src/traces.ts` does not list. The Python checks the rest:
that the traces are what it writes, and that replay catches a run that is wrong
(`python/run_trace_test.py`).

## Where the TypeScript differs

- **Names.** Functions, methods and locals are camelCase (`asJson`,
  `fromJson`, `knownAs`, `isValue`, `keymap`, `refuseIfFailed`,
  `refuseUnserved`, `syncModules`). A value class's fields keep the Python's
  names (`full_text`, `step_ms`): the wire writes a field by its name, so a
  record of one binding reads in the other.
- **Values.** A value is a primitive (not `undefined` or `NaN`), a readonly
  array of values, or an instance of a class whose fields are values. `null` is
  `None`. `key`, `equal` and `repr` stand for hashing, `==` and `repr`.
  A value class's constructor takes its fields, in order, and nothing else, so
  the wire builds any class from a record, as the Python's `kind(**fields)`
  does: `new Sampled(Time, Tick)`. The wire checks the instance holds just
  those fields, in that order.
- **Two equalities, as in the Python.** The core's `key` is the Python's: of
  one class with equal parts, so `true` is not `1`, two classes of one bare
  name differ, and `NaN` is equal to itself. It cannot tell `1` from `1.0`, as
  JavaScript has one type of number; no trace can hold a float, so no check
  sees it. The wire's `same` admits no float, and takes two classes of one
  bare name for one. Whether to have one equality is open ([the
  account][account]'s EQUALITIES); the owner has ruled out one that refuses a
  float in a run ([the ledger][ledger]'s PROGRAM_FRACTIONS).
- **The checker compares classes by shape, pyright by name.** A class with no
  fields admits any value, and `Tick` and `Double` are one type to the checker.
  Replay catches a wrong class at run time. So a parent may hand a part a
  message it does not take, if the part's class has no fields: `Placed(1,
  new Tick(1))` passes for `FirstDoubled`'s `Started`, which pyright refuses.
  In return, the checker types a row of parts exactly, at any length
  (`MachineParallel<[A, B, C]>`).
- **`readonly` is the checker's alone.** Nothing at run time refuses a mutable
  class, as the Python refuses a dataclass not frozen.
- **No `NewType`.** `Instant`, `Key`, `Url` and `Duration` are aliases of
  `number` and `string`, as a `NewType` would need a cast. `Class<T>` is
  `type[T]`.
- **Errors.** An assertion throws `AssertionError`, defined in the core, which
  runs in a browser. The Python's `ValueError` is `Error`, and its message
  cannot name a class's module, which TypeScript does not keep.
- **A class of events is its constructor**, tested by `instanceof`. A `match`
  is a chain of `if`s in the Python's order of cases.
- **What a parent is made of is an options object**, `new tea.Parent(row,
  { holds, handed, shows })`, for Python's keyword-only arguments. Every type
  is inferred, as in the Python; `handed` may be any function, as the place it
  must return is the row's, so `new Placed(0, ...)` is typed `Placed<0, ...>`
  there.
- **`monitoring(names, into, body)` takes a body**, and scopes its sink to that
  call, as a context variable scopes a `with`: a run is synchronous, and an
  `await` inside the body would escape it.
- **A sum of modules is `Performers`**, and `p.plus(q)` is Python's `p + q`.
  Python's `Performer` is both the one module and the sum, made past the
  constructor by `__new__`, which TypeScript has no way to do; so `Performer`
  and `SyncPerformer` are each one module, below `Performers`, and `NOBODY` is
  a `Performers`.
- **`run` and `play` take the program's performer always**, `NOBODY` if it
  causes nothing: a default of `NOBODY` does not type as a performer of every
  `Caused`.
- **`Read` carries a private brand**, as a class with no fields would admit
  any value, and a world with a reader would pass as a performer of `Hold` and
  `Show`. It is erased at run time, so `equal` and `repr` never see it. The
  programs' classes carry none, as above.
- **A page names `testing.Running`**, as `hosting` does not give it, though
  a host is of a run. The Python has no host beside `tea/` to show it.
- **`testing` gives `equal`**, the core's equality of values, which the Python
  writes `==`.
- **`Failed`'s first error is its `cause`**, Python's `__cause__`.
- **The test world's `hold`, `show` and `read` are arrow properties**
  (`src/tea/host/testing.ts`), so they can be handed unbound.
- **Vocabularies.** `new Vocabulary({ Point })` names its classes in an
  object. `vocabulary(ask, tea)` reads every class a module exports, as
  TypeScript has no `is_dataclass`.

[spec]: ../spec/README.md
[python]: ../python/README.md
[account]: ../docs/dev/formalization.kb/from-the-intent.md
[ledger]: ../docs/dev/claims.kb/generalized-mvc.md
[page]: page/README.md
