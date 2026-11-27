# integrated-typescript: do the front-runners compose into one TypeScript core?

## Answer

**Yes, they compose, with no two of them in conflict, but the build
found four places where the front-runners are worse together than they
looked one at a time.** One core ([`src/tea.ts`]) takes every
front-runner at once: constructor-tag routing, the reply type on the
leaf, identity by request and route, a synchronous drain, cancel
functions, dropped late replies, and fail-stop with a recorded error.
The declared-children combinator ([`src/declared.ts`]) sits beside it on
the public surface only. Program 1 runs hand-routed and declared, the
cut-down program 2 runs against a fake device, and `tsc` strict and 13
tests pass.

The four findings against the front-runners, most important first:

1. **A recorded error reaches no one** (FAILURE_POLICY, DISPATCH_SYNCHRONY).
   With a synchronous drain, a bug in `update` that runs inside an
   adapter's `.then(reply).catch(fallback)` is caught by the adapter.
   Fail-stop does its job: the instance stops, the sources stop, and the
   fallback reply is dropped. But the error is then visible only to
   someone who calls `h.failure()`. Python has a point the program always
   reaches, the `with` block's exit, where the error comes up again.
   TypeScript has no such point, so "recorded" turns into "silent" unless
   the core also notifies someone (failure test 3).
2. **`Cancel | void` lets a non-function through as a cancel**
   (COMMAND_CANCELLATION, Addendum A.1). A handler typed to return `void`
   may return any value at runtime. The adapter's
   `({canvas, scene}) => devices.get(canvas)?.draw(scene)` passes on
   whatever `draw` returns, and every earlier TypeScript loop
   (`if (cancel && !done)`) would store that value and call it on `stop`.
   Under fail-stop it is worse: the `TypeError` thrown from `stop()`
   inside the fail-stop handler replaces the real error. The fix is one
   check, `typeof cancel === "function"`. Found when program 2's tests
   failed with `c is not a function`.
3. **Declared children equal hand routes only if `batch` simplifies**
   (CHILD_ROUTING_DECLARATION). The constructor-tag core's `batch` keeps
   `none` entries and single-element batches, so a combinator that
   batches its pieces produces `batch(none, none)` where the hand-routed
   parent produces `none`. The combinator now carries a 5-line `all()`
   that drops `none` and unwraps a single entry. Without it, the
   deep-equality test against the hand-routed value fails.
4. **The complete core is over 200 lines under both counting rules**
   (LINE_BUDGET): 266 formatted lines, 213 non-blank non-comment. The
   constructor-tag core alone was 242 and 188. Of the 25 lines added
   under the second rule, the runtime accounts for 19: fail-stop, the
   handle's `failure`, the per-source `on` flag, `render` moved inside
   the drain loop so that a dispatch from `render` is not stranded, and
   the function check. The types account for 6: the leaf phantom, and
   `NoInfer`. This is the evidence the line-budget decision said would
   produce a front-runner. Of its candidates, only a budget per language
   (or a raised number) survives.

A fifth issue is smaller, and the core now has the fix (T3). Inline
handlers written in the `run` call (`{"random/int": (q, reply) => ...}`)
had implicit-`any` parameters, because the handler set was a second
place to infer the leaf set from. Wrapping `Handlers<CL>` and
`Sources<SL>` in `NoInfer` fixes this, and the T2 error text is
unchanged. The constructor-tag spike's tests annotated every handler, so
it never hit this.

## Questions from the brief

**Does every front-runner survive?** Yes. Each changed as follows:

| Front-runner | Change needed to fit | Why |
|---|---|---|
| Constructor tag | none | `variant`, `Ctor` and `{$: "map", into, of}` are copied unchanged |
| Reply type on the leaf | `Cmd.of<Q, R>` becomes `cmd(leaf)` on `interface RandomInt extends Desc<number>` | the phantom carries the reply, so the leaf set `L` replaces the effect pairs `Eff<Q, R>` |
| Request and route identity | none | the keyed list starts one source per row (test 9; making identity the request alone fails it) |
| Synchronous drain | `render` moved inside the drain loop | a dispatch from `render` was stranded in the constructor-tag core's loop |
| Cancel functions | `typeof cancel === "function"` | finding 2 |
| Late replies dropped | a per-source `on` flag, which the constructor-tag core lacked | a removed subscription's late reply would otherwise dispatch |
| Fail-stop | a `failure()` accessor on the handle | finding 1: nothing else can carry the error |
| Subscription owns the resource | none | |
| Draw command | none | |
| Declared children | `wrap` becomes a constructor per child, plus `all()` and `NoClash` | finding 3; the clash is refused with one type line |

**Declared children over constructor tags.** The combinator derives the
parent's message type in the constructor-tag envelope
(`{type: "Counter", value: C.Msg}`), and for keyed children
`{type: "Row", id: string, value: C.Msg}`. It writes every route as
`variant<any>()({type: name, id?})`. Type equality is asserted in
[`src/errors.ts`]. The values it builds deep-equal the hand-routed ones,
before and after `structuredClone` (test 6). Its errors are one line each:

```
D1: Type '"Countr"' is not assignable to type '"Reset" | "Counter"'. Did you mean '"Counter"'?
D2: Property 'Countr' does not exist on type '{ readonly Counter: Model; }'. Did you mean 'Counter'?
D3: Type 'Program<Model, Msg, RandomInt, KeydownSub>' is not assignable to type 'never'.
```

D1 is a misspelt child in a message dispatched three levels deep, D2 a
misspelt child read from the model, and D3 an own message named like a
child. D3 is one line, but it does not say "clash". A keyed list is
written like this ([`src/declared-app.ts`]):

```ts
export const list = parent<ListOwn, ListMsg>()({ Row: byId(counter, (own) => own.ids) })({
  init: [{ next: 0, ids: [] }, Cmd.none],
  update: (msg, { own, children }) => { /* edits own.ids; rows start and drop to match */ },
});
```

The core's errors stay as the constructor-tag spike measured them,
except one:

```
E1: Property '"random/int"' is missing in type '{}' but required in type 'Handlers<RandomInt>'.
E2: Property 'keydown' is missing in type '{}' but required in type 'Sources<KeydownSub>'.
E3: Type '"Stp"' is not assignable to type '"Key" | "Step"'. Did you mean '"Step"'?
E5: Argument of type '(n: number) => C.Msg' is not assignable to parameter of type 'Ctor<number, Msg>'.
```

E4 is the exception: a route whose payload is not the leaf's reply type
(`Cmd.map(KeyPressed, randomInt(1, 10))`). It runs 8 lines, ends
`Type 'number' is not assignable to type 'Key'.`, and on every line
carries the misleading `exactOptionalPropertyTypes` hint, because the
reply now rides on an optional brand.

**Fail-stop: where the error surfaces and what state remains**
([`test/failure.test.ts`]):

| Throw from | Surfaces at | Model | Afterwards |
|---|---|---|---|
| `update`, on a dispatch from outside | thrown from `dispatch` to its caller; also `failure()` | last good value | sources stopped; later dispatches dropped |
| a handler | thrown from the `dispatch` whose message emitted the command; also `failure()` | the message's update has been applied and observed | in-flight commands cancelled, sources stopped |
| `update`, in a reply made inside an adapter's `try` | **only `failure()`**: the adapter's `catch` gets it, and its fallback reply is dropped | last good value | stopped |
| `render` while starting | thrown from `run`; no handle is returned | n/a | the source started at init is stopped (Python predicted that TypeScript leaks it; it does not) |
| `observe` | thrown from `dispatch`; also `failure()` | already advanced | stopped |

**The owned resource** ([`test/program2.test.ts`]). The device is
destroyed by the core's `stop` and by fail-stop (a draw handler that
throws on the second frame), and a device that arrives after `stop` is
destroyed too. One draw is issued per frame message. The link from a
draw to its device is **only a name**. [`src/errors.ts`] compiles a
program that draws but never lists the device (`blind`) and one that
draws to `"mian"` while owning `"main"` (`misnamed`). Both draws are
dropped at runtime and nothing reports them. T2 cannot see this link,
because it maps leaves to interpreters, not commands to subscriptions.

**Size** (Prettier 3.10.1 defaults, as in the line-count finding):

| | Every formatted line | Non-blank, non-comment |
|---|---|---|
| Core, [`src/tea.ts`] | 266 | 213 (types 53, values 33, runtime 127) |
| Combinator, [`src/declared.ts`] | 171 | 145 |
| Constructor-tag core, for comparison | 242 | 188 (47, 33, 108) |

**Open decisions with no front-runner.** The build forced none of them,
but it had to pick an answer for each:

- **Node brand.** Optional: there is no marker. `forged`, a hand-written
  node with an unhandled leaf, still compiles ([`src/errors.ts`]).
- **Reserved node names.** The reserved key `$`, inherited from the
  constructor-tag core. Nothing in the build pressed on it, and a leaf
  with a `$` field was not tested.
- **Stale child replies.** No instance number. A test pins the hazard:
  an id that is removed and added again receives the old row's late
  reply, and the fresh row's `step` becomes 10. Argued and not tested:
  under request-and-route identity, a row removed and re-added *within
  one drain* keeps its old source, because the reconcile sees an
  unchanged subscription. A device-owning row would then never send its
  new incarnation `ready`. The instance-field candidate fixes both.

## Reproduce

```sh
cd spikes/integrated-typescript && pnpm install
pnpm exec tsc --noEmit && pnpm test     # clean; 13 tests pass
# Error texts, with the expect-error directives removed:
rm -rf trash/noexpect && cp -r src trash/noexpect &&
  sed -i 's|// @ts-expect-error \([A-Z][0-9]\)|// \1|' trash/noexpect/errors.ts &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["noexpect"]}' > trash/tsconfig.noexpect.json &&
  pnpm exec tsc --noEmit -p trash/tsconfig.noexpect.json
# Line counts:
p() { pnpm dlx prettier@3.10.1 --stdin-filepath x.ts < "$1" 2>/dev/null; }
c() { grep -v '^\s*$' | grep -vc '^\s*\(//\|\*\|/\*\)'; }
for f in src/tea.ts src/declared.ts; do p $f | wc -l; p $f | c; done
```

Mutation checks: `./mutate.sh` applies each of the following to a
scratch copy and requires the tests to fail. They fail where shown:

- the truthy `cancel &&` check in place of `typeof`: tests 11 and 12;
- dropping `stop()` from the fail-stop handler: tests 1 to 5 and 12;
- dropping the recorded failure: tests 1 to 3 and 12;
- dropping the late-device destroy: test 13;
- dropping `all()`'s `none` filter: test 6;
- identity by the request alone: test 9.

## What I would change in the spec

- **D3 / F9 (fail-stop):** say where a TypeScript application learns of
  the error. A recorded error alone is not an answer. The cheapest
  answers, untested here, are an `onFailure` callback in `run`'s
  options (one line, and F7 stays free of `queueMicrotask`) or a
  `queueMicrotask` rethrow (the host's uncaught-error report). I would
  take the callback.
- **A.1:** "A handler may return a function that cancels it; any other
  return value is ignored." The core checks the type instead of
  truthiness.
- **F6 (declared module):** the core's `batch` should drop `none` and
  unwrap a single command, or the module must, so that composed values
  equal the hand-written ones. In the core this is about 3 lines, and it
  makes test literals shorter everywhere.
- **Q1:** a complete TypeScript core is 213 lines under the more lenient
  rule. Either raise the number or adopt a per-language budget.
- **Resource:** state that a command reaches a resource by name only,
  and that a draw to a name with no live owner is dropped silently.

## Not tested

- Effect handlers, workers, program 3, a real device or real frames.
- The `on` flag: no test has a removed source that keeps replying (the
  fakes unsubscribe).
- Explicit `stop()` mid-batch, and a cancel function that throws.
- Three or more levels, compile time, and editor hovers.
- The `onFailure` callback and the microtask rethrow, which are proposed
  above and were not built.

[`src/tea.ts`]: src/tea.ts
[`src/declared.ts`]: src/declared.ts
[`src/declared-app.ts`]: src/declared-app.ts
[`src/errors.ts`]: src/errors.ts
[`test/failure.test.ts`]: test/failure.test.ts
[`test/program2.test.ts`]: test/program2.test.ts
