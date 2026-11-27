# elm-style-types: what the Elm-style branch of D1 costs and buys

## Answer

**Hypothesis 1 is refuted on two of its three legs.** An Elm-style design
meets Q2 (plain-equality tests) and F7 (runs in a worker) as written. The only
sentences it violates are the ones that restate D1's first-order answer: the
acceptance test's "no function appears in any ... command or subscription",
and F3's "Outputs are data". So the spec does not exclude this branch by
independent argument. It assumes the answer.

**D2's Elm-style consequence is also wrong.** "Equality can't work on
functions, and explicit keys are mandatory" does not hold. Subscription
identity is structural equality of the _request_ (the data half of a leaf),
with every leaf that has an equal request served by one source and the reply
fanned out to each leaf's current mapper. Elm's own effect managers work this
way. This spike uses no keys at all, so the brief's "explicit subscription
keys" was replaced, on purpose, by evidence that they are unnecessary.

What the branch buys is type simplicity. Nesting never changes a command's
effect type: `map : (A -> M, Cmd<A, E>) -> Cmd<M, E>`. So T2 needs no
recursive type to dig leaf tags out of wrappers, and inference stays exact at
any depth with no annotations beyond `Model` and `Msg`. What it costs: a
discipline (named, module-level mapper functions, or Q2 equality breaks), the
loss of command serialization (postMessage, structured clone), and a new
public descriptor constructor per adapter command (`randomInt(min, max,
toMsg)`), which is the same burden hypothesis 4's phantom descriptor puts on a
first-order design.

Expressiveness: none of the three acceptance programs needs what a function
can do and a data tag cannot. Program 1's mappers are all exactly
`x => ({type: K, field: x})`.

## Evidence

All from `spikes/elm-style-types/`:

```
pnpm install && pnpm exec tsc --noEmit && pnpm test   # 11 pass, 0 fail
```

### Layout

- [`src/tea.ts`] core: types, `Cmd`/`Sub` with `none`/`of`/`batch`/`map`,
  `run`, and a `simulate` test interpreter. 189 non-blank, non-comment lines
  as written, 224 after Prettier (`pnpm dlx prettier@3 --stdin-filepath x.ts <
  src/tea.ts`): over Q1's 200 target, with no trimming attempted.
- [`src/keyboard.ts`], [`src/random.ts`] adapters. `random` is the invented
  command with a reply.
- [`src/counter.ts`] < [`src/pair.ts`] (two counters) < [`src/app.ts`]: program
  1, the counter two levels deep. The innermost counter issues `randomInt` on
  `R`.
- [`test/types.test.ts`] T2/T3 checks, [`test/update.test.ts`] Q2,
  [`test/run.test.ts`] runtime end to end in Node with fake interpreters.

### Type machinery (T2, T3)

Beyond Addendum A.1's four function types, the core adds about 22 lines of
types, all non-recursive:

| Piece                                    | Lines | Role                                    |
| ---------------------------------------- | ----- | --------------------------------------- |
| `Eff<Q, R>`                              | 4     | type-level request/reply pair           |
| `Cmd<M, E>`, `Sub<M, E>`, 2 brand decls  | 10    | phantom `M`, `E`; Cmd and Sub disjoint  |
| `MsgOf`, `EffOf`                         | 2     | let `batch` infer a union of `E`        |
| `Handlers<E>`, `Sources<E>`              | 6     | key-remapped mapped type: the T2 check  |

No conditional type walks a tree; depth is invisible to the types. I did not
build the first-order side, so the comparison count is the sibling spike's to
supply. The structural reason the Elm side is small: a first-order `tag(k,
cmd)` must change the type to record `k` (that is what routes the reply), so
any type that needs leaf tags must unwrap every level. Elm-style `map` erases
the route into a function and leaves `E` untouched.

Inference: `CE<typeof app>` is exactly `Eff<RandomInt, number>` and `SE<typeof
app>` is exactly `Eff<KeydownSub, Key>` through two levels of `map` and one
`batch`, asserted with an `Equal` check in `test/types.test.ts`.

Errors, quoted from `tsc` with the `@ts-expect-error` lines removed (file
`test/types.test.ts`):

- Missing handler (T2):
  `Property '"random/int"' is missing in type '{}' but required in type 'Handlers<Eff<RandomInt, number>>'.`
- Missing source:
  `Property 'keydown' is missing in type '{}' but required in type 'Sources<Eff<KeydownSub, Key>>'.`
- Handler with the wrong reply type:
  `Type '(_c: RandomInt, reply: (s: string) => void) => void' is not assignable to type 'Handler<RandomInt, number>'. ... Type 'string' is not assignable to type 'number'.`
- Wrong mapper at the call site, `randomInt(1, 5, KeyPressed)`:
  `Argument of type '(key: Key) => Msg' is not assignable to parameter of type '(n: number) => Msg'.`
  This error only exists in the Elm-style branch, and it lands on the line
  that is wrong.

Two weaker spots:

- A `Cmd` passed where a `Sub` is expected gives a six-line error that leaks
  the internal node shape and brand symbols (`Types of property '[cmdBrand]'
  are incompatible`). Before the brands were made mutually exclusive, a `Cmd`
  was silently accepted as a `Sub` and its source went unrequired. That was a
  real T2 hole, found and fixed here.
- `update` written as a standalone arrow returns an array, not a tuple:
  `Type '(Model | Cmd<...>)[]' is not assignable to type 'readonly [...]'. Target requires 2 element(s) but source may have fewer.`
  The fix is the identity helper `program({...})`, which gives `update` a
  contextual tuple type. This is independent of D1; a first-order core has the
  same problem.

### Q2: how close to plain equality

`node:assert`'s `deepEqual` compares functions by reference. If `map` stores
`(f, inner)` as a node instead of composing a closure, and every mapper is a
module-level constructor (`GotStep`, `Left`, `Pair`), then:

```ts
assert.deepEqual(A.app.update(A.Pair(P.Left(C.KeyPressed(key("KeyR")))), { pair: p0 }), [
  { pair: p0 },
  Cmd.map(A.Pair, Cmd.map(P.Left, randomInt(1, 5, C.GotStep))),
]);
```

passes, and the same assertion with `P.Right` fails. Subscriptions compare the
same way. The three options from the brief:

- **Stable named functions**: want. Zero API, literal Q2. The cost is a
  discipline the types do not enforce. An inline `step => ({type: "GotStep",
  step})` is behaviorally identical and fails equality (tested). A mapper that
  closes over the model (tempting for "left counter uses arrows, right uses
  WASD") also fails; the fix is to route the raw reply in and decide in
  `update`, which is what a data tag forces anyway.
- **Test interpreter**: want, as the one test helper in the core (6 lines).
  `simulate(cmd, { "random/int": q => q.max })` returns
  `[Pair(Right(GotStep(5)))]`: it checks routing end to end without caring how
  the mappers were written, and its fakes table is type-checked against the
  command's `E`.
- **Equality ignoring functions**: do not want. It would pass `Left` where
  `Right` was meant, which is exactly the bug routing tests exist to catch.

Mutation check: storing a composed closure in `map` instead of `(f, inner)`
fails the two-levels test; dropping fan-out, sharing, or teardown each fails a
runtime test.

### Subscription identity without keys

Both counters subscribe to `{type: "keydown"}`. The runtime starts one source
(`starts === 1`), and each key reaches both counters through their own mapper
chain (`test/run.test.ts`). Nobody picks a key, so children cannot collide. On
each reconcile the mapper list for an identity is rebuilt, so the latest
mappers win, as in Elm.

Where this differs from keyed identity: two subscribers with equal requests
get the same stream. That is right for keydown and frame. For a source whose
stream should differ per subscriber (an independent random stream, say), the
request must carry a distinguishing field, which is a key, but chosen only
where the semantics need it and by the program that knows. Keys everywhere
would force a choice the existing design avoids: either leaf authors pick them
(siblings collide) or `map` takes a key segment, which is the first-order
path coming back in.

## What I would change in the spec

| Sentence                                                                                   | Rewording that admits Elm-style                                                                                                                   | Worse, or different?                                         |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| F3 "Outputs are data."                                                                     | "Outputs are inert. `update` returns descriptions it never performs; a description may hold pure functions that the runtime applies to replies." | Different. Loses serialization, which no requirement uses.   |
| Acceptance: "no function appears in any model, message, command or subscription"           | "... in any model or message, and none is called by the program"                                                                                  | Different, and it stops pre-deciding D1.                     |
| D1 Elm-style bullet: "Simpler to build."                                                   | "Simpler types: depth never changes a command's type."                                                                                            | Better: says where the simplicity is.                        |
| D2: "If D1 is Elm-style, equality can't work on functions, and explicit keys are mandatory." | "If D1 is Elm-style, identity is equality of the request part; equal requests share one source."                                                 | The original is false (this spike).                          |
| D1 first-order bullet: "keeps the plain and Effect flavors most cleanly interchangeable"   | drop                                                                                                                                              | Unsupported: mappers live in the program, not the handlers, so P5 holds equally. |

Q2, F7, F11, F12 and P5 need no change.

My position: if the sibling's first-order types come back readable at two
levels (hypothesis 3, good direction), first-order wins on serializability at
little cost. If they come back unreadable or need annotations, Elm-style is
the better design, and the spec's current wording is the only thing against
it.

## Not tested

- Workers: the core uses no DOM, but nothing was run in a worker. No command
  crosses a worker boundary in any acceptance program.
- A source that replies synchronously while starting: its first reply is
  dropped (the mapper list is filled after the start call). A handler that
  replies synchronously works (tested), after a temporal-dead-zone bug found
  here.
- Programs 2 and 3, the Effect flavor, D3 failure policy, render coalescing.
- Error readability at three or more levels; the types predict no change.

[`src/tea.ts`]: src/tea.ts
[`src/keyboard.ts`]: src/keyboard.ts
[`src/random.ts`]: src/random.ts
[`src/counter.ts`]: src/counter.ts
[`src/pair.ts`]: src/pair.ts
[`src/app.ts`]: src/app.ts
[`test/types.test.ts`]: test/types.test.ts
[`test/update.test.ts`]: test/update.test.ts
[`test/run.test.ts`]: test/run.test.ts
