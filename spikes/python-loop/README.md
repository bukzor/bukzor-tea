# python-loop: does the runtime loop port to Python unchanged?

**Mostly yes. The ordering and the four pieces of lifecycle bookkeeping carry
over line for line. Five things do not port mechanically.** The loop is
[`tea.py`][tea], ported from [`../runtime-loop/run.ts`][ts]. Every claim below
is pinned by a test in [`tea_test.py`][tests]. To reproduce:

    cd spikes/python-loop && uv sync && uv run pytest -q && uv run pyright && uv run ruff check . && uv run ruff format --check .

Result: 33 passed. pyright strict and ruff report nothing. Each guard below
was also watched going red. `uv run python mutate.py NAME` writes
`trash/NAME/` with one guard removed (`late-binding`, `no-preassign`,
`no-fail-stop`, `no-thread-check`, `no-exit-raise`). Then run
`cd trash/NAME && uv run --project ../.. pytest -q`. Each mutant fails 1 to 5
tests.

## Where the port is not mechanical

1. **Closures in a loop capture variables, not iterations.** In TypeScript,
   `for (...) { let done; let cancel; ... }` gives each command its own
   `done`, `cancel` and `send`. Transliterated into Python, every reply closure
   in a batch shares the last command's variables. The first reply then goes
   out tagged as the second command, and the second reply is dropped as a
   duplicate (test `it_keeps_each_commands_reply_state_separate_within_a_batch`,
   red on the inlined mutant: `[Tagged(tag='b', value=1)] != [Tagged('a', 1),
   Tagged('b', 1)]`). The fix is one function per command (`_perform_one`).
   ruff's B023 flags the mutant (`Function definition does not bind loop
   variable cancel`), so the lint catches this trap if B is enabled.
   pyright does not flag it.
2. **The microtask has no loop-free equivalent, and the swallowing bug is the
   same.** Python has no `queueMicrotask` without an event loop. The Python
   idiom `try: reply(await fetch()) except Exception: reply(fallback)` catches
   a bug in `update` exactly as `.then(reply).catch(...)` does (test
   `it_surfaces_an_update_bug_that_the_adapter_swallowed_on_exit`). The
   replacement is fail-stop plus a recorded error. The loop stops, so the
   fallback reply is dropped. `loop.error` holds the exception, and `__exit__`
   raises it again outside the adapter's stack. The cost: an application that
   sits in `await` inside the `with` block learns of the bug only when the
   block ends.
3. **Threads are a real second caller.** JavaScript has one thread, so F8's
   "one at a time, no re-entrancy" is free. In Python, a handler that replies
   from a `threading.Thread` would run `update`, the handlers and `render` on
   that thread. The core stays synchronous and asyncio-free. It records its
   owning thread, and `dispatch` and `stop` raise `RuntimeError("called from a
   thread that does not own this loop")` anywhere else (5 lines). Marshalling
   is the adapter's job: `loop.call_soon_threadsafe(reply, r)` (tests
   `it_rejects_a_reply_from_a_foreign_thread`,
   `it_accepts_a_thread_reply_marshalled_by_the_adapter`). A handler that
   replies from an asyncio task on the owning thread needs nothing (test
   `it_runs_handlers_written_with_asyncio_with_no_asyncio_in_the_core`).
   **No lock is needed. A lock would be the wrong fix**, because it would let
   `update` and `render` run on arbitrary threads. Evidence about the race
   itself is weak: with the guard removed, 8 threads dispatching 16000
   messages lost none in 3 runs under the GIL and 1 run on free-threaded
   3.14t (`uv run python race.py`, after
   `uv run python mutate.py no-thread-check`). In every run `update` ran
   on a worker thread and never on the main thread, so thread affinity is the
   failure that actually shows up.
4. **`Cancel` must return `object`, not `None`.** `asyncio.Task.cancel`
   returns `bool`, and pyright rejects it as a `Callable[[], None]`.
5. **Routing is by class, not by a `type` string.** Interpreter tables are
   `Mapping[type, Handler]`. Two adapters cannot collide on a name, and a user
   command cannot be mistaken for the core's `Batch` or `Tag`. That removes
   the `runtime-loop` spike's F6 concern about reserved names.

## Identity: the value is its own key

Frozen dataclasses hash and compare structurally, so `(tags, desc)` is the
dict key and the 6-line `key` function is deleted (`Loop._reconcile`). Of the
collisions in the TypeScript spike's list:

| TypeScript `key`                 | Python value as key                                     |
| -------------------------------- | ------------------------------------------------------- |
| key order matters if naive       | does not arise: fields are positional                   |
| `NaN` == `null`                  | distinct, but see the new failures                      |
| `-0` == `0`                      | still equal                                             |
| every `Date` equal               | distinct by value                                       |
| every `Map` equal                | `dict` is unhashable: `TypeError`, then fail-stop       |
| every function equal             | equal only to the same object                           |
| `BigInt` throws                  | fine                                                    |
| `{x: undefined}` != `{}`         | does not arise                                          |

New failures (tests `DescribeIdentity`):

- `1`, `1.0` and `True` are one subscription.
- A `NaN` field is unequal to itself, so the source restarts at every
  reconcile. So does any field whose class hashes by identity: a plain
  class, a fresh lambda.
- A `list`, `dict`, `set` or non-frozen dataclass field raises `TypeError:
  unhashable type` at reconcile. Under fail-stop this stops the program and
  tears down its sources.
- Two classes with identical fields are distinct, which is correct.

## Failure (D3): fail-stop is cheap

Fail-stop is 4 lines in `_drain` (`except`, record, `stop()`, `raise`). Making
a swallowed error observable takes 3 more: the `error` attribute and the
re-raise in `__exit__`. The TypeScript spike predicted 3. Fail-stop catches
throws from `update`, handlers, `observe`, `render` and source starts alike.
State after a throw (tests `DescribeFailStop`):

- The instance is stopped. The queue is cleared, live sources are stopped,
  in-flight commands are cancelled, and later replies and dispatches are
  dropped.
- After a throw from `update`, `model` is the last good value. After a throw
  from a handler, the model has already advanced and been observed, and the
  rest of the batch never runs.
- A failure during `__init__` stops the sources that had already started. In
  the TypeScript spike, the same case leaked them, and nobody had tested it.

## Cancel, stop, and the handle

The four pieces of bookkeeping carry over unchanged: the in-flight set, the
per-command `done` flag, the per-source `on` flag and the instance's
`stopped` flag. The per-command flag needs its own function scope (point 1).
The TDZ bug (a handler that replies synchronously before `cancel` is
assigned) also occurs in Python, as `NameError: cannot access free variable
'cancel'`, and the fix is the same: assign `None` first.

**A context manager is the natural handle.** `with Loop(...) as h:` stops on
exit, and the exit is where a swallowed error resurfaces. `Loop(...)` starts
the program in its constructor, as `run` does.

## Q1

`tea.py` is **227 lines** after `ruff format`, of which 44 are blank or
comments. Prettier formatted `run.ts` to 153. Python adds fail-stop, the
thread guard, the context manager and docstrings, and loses the `key`
function. Most of the difference is vertical style: one statement per line,
mandatory blank lines, and multi-line dataclasses and signatures. A
200-line budget is unrealistic for a typed Python core unless Q1 counts
non-blank lines.

## F7, F8, F9: which sentences are true only of JavaScript

- **F7**: "it needs only the language and `queueMicrotask`" is JavaScript
  only. The Python core needs only the standard library, with no event loop.
  "so it runs unchanged in a worker or in Node" is also JavaScript only. The
  Python version would read: it runs unchanged in any thread or process, but
  each instance belongs to the thread that created it.
- **F8**: "Messages are processed one at a time, in dispatch order, with no
  re-entrancy" is a consequence of one thread in JavaScript. In Python it
  holds only under thread confinement, and "dispatch order" has no meaning
  across threads. The guard makes it true by refusing foreign threads.
- **F9**: every sentence holds, with two qualifications. `stop` must be called
  from the owning thread. "returns a handle" should be "returns a handle that
  is also a context manager".

## What I would change in the spec

- **F7, F8**: replace `queueMicrotask` with "the core is synchronous and is
  owned by one thread. An adapter whose work finishes on another thread or
  event loop marshals its reply back." This is language-neutral, and a
  JavaScript core meets it for free.
- **D3**: fail-stop with a recorded error that the handle re-raises. In both
  languages this replaces the microtask's role of reporting errors.
- **F2, D2** (Python): define "data" as hashable values with value equality,
  and forbid `NaN` and identity-hashed fields.
- **A.1**: `Cancel` returns `object` (or `unknown`), so that a native cancel,
  such as `Task.cancel`, fits without a wrapper.

## Not tested

- Python typing (T1 to T3), which belongs to the sibling `python-types` unit.
- A Python handler with no `except`: asyncio reports its exception only as
  "Task exception was never retrieved", at garbage collection.
- An `on_error` hook as an alternative to re-raising on exit.
- A `stop` function or a cancel that throws during `stop()`.
- Two commands that return the same cancel object. They collide in the
  in-flight set, as they do in TypeScript.
- Performance and real adapters.

[tea]: tea.py
[ts]: ../runtime-loop/run.ts
[tests]: tea_test.py
