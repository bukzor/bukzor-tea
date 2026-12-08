# The spec in TypeScript

The Python binding of [the spec][spec], at commit `3cab9bb`, written again in
TypeScript to be read beside it. Read [the Python's README][python] for what
each module is: the layout is the same, module for module, and this README says
only where the TypeScript differs, and why.

## Layout

- `src/tea/core/`, `src/tea/record/`: the Python's `tea/core/` and
  `tea/record/`, module for module, each with one facade named for it
  (`core.ts`, `record.ts`). `src/tea/record/core.ts` is the record's one edge
  to the core.
- `src/tea/tea.ts`: what a program is written with, `import * as tea from
  "./tea/tea.ts"`; `src/tea/browser.ts`: a browser host's events.
- `src/ask.ts`, `src/canvas.ts`, `src/counter.ts`, `src/book.ts`, `src/web.ts`:
  the programs, and what the book causes.
- `src/traces.ts`: the traces under `spec/*/traces/`, each with the program it
  records, its monitor's name and its vocabulary.
- Each module's test is beside it, `x.test.ts` for `x.ts`.

Not here yet: `tea/host/`, the pump and the host, and so no way to write a
trace; `layering.py`'s check of the imports. `page/` is the canvas page of
2026-12-04, written against modules since removed; it is rewritten once the
host is.

## Checks

From `typescript/`:

    pnpm install
    pnpm check   # tsc --noEmit, strict, over src/
    pnpm test    # every test, among them the replay of each trace under spec/

The traces are the Python's, read from `spec/` in the working tree and never
written here. `pnpm test` replays each against this binding's run of its
program, and names each record the run does not reproduce. It fails on a trace
under `spec/` that `src/traces.ts` does not list. The Python checks the rest:
that the traces are what it writes, and that replay catches a run that is wrong
(`python/run_trace_test.py`).

## Where the TypeScript differs

- **Names.** Functions and locals are camelCase (`asJson`, `fromJson`,
  `knownAs`, `isValue`, `keymap`). A value class's fields keep the Python's
  names (`full_text`, `step_ms`): the wire writes a field by its name, so a
  record of one binding reads in the other.
- **Values.** A value is a primitive (not `undefined` or `NaN`), a readonly
  array of values, or an instance of a class whose fields are values. `null` is
  `None`. `key`, `equal` and `repr` stand for hashing, `==` and `repr`.
  A value class's constructor takes its fields, in order, and nothing else, so
  the wire builds any class from a record, as the Python's `kind(**fields)`
  does: `new Sampled(Time, Tick)`. The wire checks the instance holds just
  those fields, in that order.
- **Two equalities, as in the Python.** The core's `equal` tells two classes
  of one name apart and admits a fraction; the wire's `same` does neither, and
  `true` is not `1`. Which is the one equality waits on the owner
  ([`unruled.kb/`][unruled]).
- **The checker compares classes by shape, pyright by name.** A class with no
  fields admits any value, and `Tick` and `Double` are one type to the checker.
  Replay catches a wrong class at run time. In return, the checker types a row
  of parts exactly, at any length (`MachineParallel<[A, B, C]>`).
- **`readonly` is the checker's alone.** Nothing at run time refuses a mutable
  class, as the Python refuses a dataclass not frozen.
- **No `NewType`.** `Instant`, `Key`, `Url` and `Duration` are aliases of
  `number` and `string`, as a `NewType` would need a cast. `Class<T>` is
  `type[T]`.
- **Errors.** An assertion throws `AssertionError`, defined in the core, which
  runs in a browser. The Python's `ValueError` is `Error`, and its message
  cannot name a class's module, which TypeScript does not keep.
- **A class of events is its constructor**, tested by `instanceof`. A `match`
  is a chain of `if`s in the Python's order of cases. One case moves:
  `Canvas.update` takes a `Placed` message first, so the checker narrows the
  rest.
- **`monitoring(names, into, body)` takes a body**, and scopes its sink to that
  call, as a context variable scopes a `with`: a run is synchronous, and an
  `await` inside the body would escape it.
- **Vocabularies.** `new Vocabulary({ Point })` names its classes in an
  object. `vocabulary(ask, tea)` reads every class a module exports, as
  TypeScript has no `is_dataclass`.

[spec]: ../spec/README.md
[python]: ../python/README.md
[unruled]: ../docs/dev/unruled.kb/
