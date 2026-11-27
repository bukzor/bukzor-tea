# constructor-tags: a tag that is a constructor to the types and data to the runtime

## Answer

**Yes, the hybrid works, and it takes the better half of each branch.** A
command tree is plain data (`structuredClone` and `deepStrictEqual` hold with
no naming discipline), while the types are Elm-style's: non-recursive, about
29 lines against first-order's 128 and Elm-style's 22, and inference is exact
through two levels with no annotation beyond `Model` and `Msg`. Every error in
the comparison is as good as Elm-style's, and the misspelt tag, first-order's
worst error, becomes a one-line error on the line that is wrong.

Three findings go against the brief:

1. **The brief's spelling `variant<"Step", number>()` cannot work.** TypeScript
   types are erased, so the tag must be passed as a value. Taking the message
   type instead works better: `variant<Msg>()({type: "Step"})` checks the tag
   against `Msg` and infers the value type from it, so the user's message
   declarations stay ordinary unions (below).
2. **The hybrid dictates first-order's envelope.** The runtime builds a
   message as `{...into, value}`, so every variant that is a mapping target has
   its payload in a field called `value`. Elm-style's `{type: "GotStep", step}`
   is not expressible. That is the price of the value being data.
3. **The data/type link is unchecked at the node level** (H1 below), like both
   siblings: a hand-built node literal passes as any `Cmd`. Only the
   constructor is unforgeable.

## Surface

[`src/tea.ts`]: 166 non-blank, non-comment lines including a working `run`
(188 after Prettier), under Q1's 200.

- `variant<Msg>()(template)` returns `Ctor<A, Msg>`: a function
  `(value: A) => Msg` that also carries `into: template`, branded with a
  type-only unique symbol so only `variant` can make one.
- `Cmd.of<Q, R>(req)` / `Sub.of`: an adapter's leaf, whose message is its reply.
- `Cmd.map(ctor, cmd)`, `batch`, `none`, and the same on `Sub`. `map` accepts
  only a `Ctor` and stores `{$: "map", into, of}`, never the function.
  `map(c, none)` is `none`.
- `Handlers<E>` / `Sources<E>`, `program(...)`, `run(program, {handlers, sources})`.

Program 1: [`src/counter.ts`] (keydown moves the count, `R` issues
`Cmd.map(Step, randomInt(1, 10))`) inside [`src/panel.ts`] inside
[`src/app.ts`]. [`src/keyed.ts`] is a list of counters. Mistakes the types must
reject are in [`src/errors.ts`].

## Reproduce

```sh
cd spikes/constructor-tags && pnpm install
pnpm exec tsc --noEmit && pnpm test        # clean; 9 tests pass
# The full error texts, with the expect-error directives removed:
cp -r src trash/noexpect && sed -i 's|// @ts-expect-error \([A-Z][0-9a-z]*\)|// \1|' trash/noexpect/errors.ts &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["noexpect"]}' > trash/tsconfig.noexpect.json &&
  pnpm exec tsc --noEmit -p trash/tsconfig.noexpect.json
# Elm-style's errors for the same mistakes, under this compiler and flags:
cp -r ../elm-style-types/src trash/elm && cp probes/elm-compare.ts trash/elm/ &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["elm"]}' > trash/tsconfig.elm.json &&
  pnpm exec tsc --noEmit -p trash/tsconfig.elm.json
```

TypeScript 5.9.3, the same strict tsconfig as first-order-types
(`exactOptionalPropertyTypes`, `noImplicitReturns`). The elm-style spike itself
pins TypeScript 7; its errors were regenerated here under 5.9.3 so the three
columns share a compiler. (Its keyboard adapter's DOM errors in that run are
expected: this tsconfig has no DOM lib.)

## Answers to the brief

**Does it reject a closure and accept a constructor?** Yes. A plain arrow (X1)
and an arrow with a hand-attached `into` (X2) are both rejected at the
argument:

```
X1: Argument of type '(n: number) => { type: "Step"; value: number; }' is not assignable to parameter of type 'Ctor<number, { type: "Step"; value: number; }>'.
      Type '(n: number) => { type: "Step"; value: number; }' is not assignable to type '{ readonly into: object; readonly [ctorBrand]: true; }'.
X2: Argument of type '((n: number) => Msg) & { into: { type: string; }; }' is not assignable to parameter of type 'Ctor<number, Msg>'.
      Type '((n: number) => Msg) & { into: { type: string; }; }' is not assignable to type '{ readonly into: object; readonly [ctorBrand]: true; }'.
```

Readable: it names `Ctor` on the line that is wrong. It does not say "use
`variant`", and a doc comment on `Ctor` is the only place that hint can live.

**Errors side by side.** First-order quotes are from its README (same
compiler and flags). Elm-style quotes are from `probes/elm-compare.ts`.

| Mistake | First-order | Elm-style | Constructor tags |
| --- | --- | --- | --- |
| Missing handler (T2) | `Property '"random/int"' is missing in type '{}' but required in type 'Handlers<RandomInt>'.` | same, `Handlers<Eff<RandomInt, number>>` | E1: same as Elm-style |
| Missing source | `Property 'keydown' is missing ...` | same | E2: same |
| Misspelt tag | E4: on `update:`, 9 levels deep, last line `Type '"Countr"' is not assignable to type '"Counter"'.`, plus a wrong `exactOptionalPropertyTypes` hint | at the hand-written constructor: `Type '"Lfet"' is not assignable to type '"Left" \| "Right"'.` | E4, at `variant`: `Type '"Countr"' is not assignable to type '"Counter"'.` One line. |
| Wrong mapper (the child's own `Step`) | no analogue: a tag is a string | on the argument: `Argument of type 'Cmd<Msg, Eff<RandomInt, number>>' is not assignable to parameter of type 'Cmd<number, ...>'`, 8 lines ending `Type '{ readonly type: "Key"; ... }' is not assignable to type 'number'.`, and a second error on `update:` | E4b: identical to Elm-style, both errors |
| Forgotten wrap | E5: on `update:`, "Two different types with this name exist, but they are unrelated", last line `Type '"Key"' is not assignable to type '"Counter"'.` | same shape, 11 lines, last line `Property 'msg' is missing ...` | E5: same shape, 15 lines, last line `Type '"Key"' is not assignable to type '"Counter"'.` |
| Parent forgets a child message (T1) | E3: `... \| undefined' is not assignable to ...` plus `TS7030: Not all code paths return a value.` | same | E3: same |

Verdict: equal to Elm-style everywhere, and better than first-order on the
misspelt tag, the one place first-order was bad. The forgotten-wrap error is
long in all three designs; it is a property of nesting `Msg` types with the
same name, not of D1. All three share the misleading
`exactOptionalPropertyTypes` hint and the `Req & {...}` / `{kind: "none"} & {...}`
node internals in their deeper lines.

One placement detail: inside `program({...})`, a wrong mapper reports twice,
on the argument and on `update:`. That is why E4b needs two directives.

**Is the value data?** Yes ([`test/data.test.ts`]):

- `structuredClone` of the command `update` returns two levels down, and of
  the subscription tree, deep-equals the original.
- `Cmd.map(variant<A.Msg>()({type: "Panel"}), Cmd.map(variant<P.Msg>()(...), ...))`,
  with fresh constructors made inline, deep-equals what `update` returned
  through the exported ones. Nothing has to be named or module-level.
- The tree is literally
  `{$: "map", into: {type: "Panel"}, of: {$: "map", into: {type: "Counter"}, of: {$: "map", into: {type: "Step"}, of: {type: "random/int", min: 1, max: 10}}}}`.

Mutation checks: storing the function instead of `into` fails 6 of 9 tests
(including the structuredClone test); applying templates in the
wrong order fails both runtime tests; dropping the route from subscription
identity fails the keyed runtime test; dropping `map(c, none) = none` fails
its test.

**Keyed children.** The template is any part of the variant except `value`, so
an id is just another field:
`const CounterAt = (id: number) => variant<Msg>()({type: "Counter", id})`.
`CounterAt(1)(C.Step(3))` is `{type: "Counter", id: 1, value: {type: "Step", value: 3}}`,
and the stored route is `{type: "Counter", id: 1}`: data, comparable, and
clonable (tested). This is first-order's `wrap({type, id}, cmd)` reached from
the other side; the constructor is the wrap template with a call signature
added. Making a constructor per render is free because equality never looks
at the function.

**Lines of types.** Counting as the Elm-style spike did (excluding A.1's four
function types and `Program`): Elm-style's 22, plus 5 for `Ctor` and its brand,
plus 2 for `Template` and `ValueOf`, about 29. `variant` itself is a 4-line
value whose signature carries the `Extract<M, T>` that checks the tag. Nothing
is recursive, so depth stays invisible to the types, as in Elm-style. The
first-order core is 128 lines because `tag` changes the type at each level.

**F11 and T3: what the declarations look like.**

```ts
export type Msg =
  | { readonly type: "Key"; readonly value: Key }
  | { readonly type: "Step"; readonly value: number };

export const KeyPressed = variant<Msg>()({ type: "Key" });
export const Step = variant<Msg>()({ type: "Step" });
```

The message type is an ordinary discriminated union, written first and
independently of the helper. Each constructor is one line naming a type the
user already wrote. `update` is untouched: it switches on `msg.type` and
narrows as usual. So F11 holds as worded: nothing constrains how `update` is
written. What is constrained is the message *shape*: a variant used as a
mapping target must carry its payload in `value`. Variants that are never
mapping targets (`Reset`) are free. T3 holds at the same level as Elm-style:
`update`'s parameters are annotated, `program` infers the effect rows
([`test/types.test.ts`]), and `variant<Msg>()` repeats a type the user owns
rather than adding one. Making constructors without a `Msg` type,
`variant("Step")<number>()`, would work too (curried for the same erasure
reason) but derives the union instead of checking against it; not built.

**What this gives up.**

- From Elm-style: any mapper that computes. A reply that should become one
  of several messages (`ok` vs `error`), or a mapper that closes over the
  model, must be routed in raw and decided in `update`. Free choice of the
  payload field name. And the shared-source subscription model: identity is
  request plus route, so two counters subscribing to keydown get two sources
  (the keyed runtime test asserts `starts === 2`). Elm-style shared one and
  fanned out. Both are correct; this one is hypothesis 5's "structural identity
  over the whole tagged subscription".
- From first-order: inline routing with no declaration (`tag("Step", cmd)`).
  Here a constructor exists per variant; inline `variant<Msg>()({type: "Step"})`
  works but is longer than `tag`. Also first-order's command type records the
  route; nothing in program 1 used that.
- Neither branch had this cost: a `Ctor` is itself a function, so it must not
  be stored in a model or message (F2). Only its `into` is data.

**H1, a hole both siblings share.** `src/errors.ts` ends with
`const forged: Cmd<C.Msg> = {$: "map", into: {type: "Nope"}, of: {type: "x"}}`,
which compiles: its template is never checked against `C.Msg`, and its
request `x` requires no handler. The brands on `Cmd` are optional, so any
structurally valid node passes. First-order's README reports the same for
`{}`, and Elm-style's `{kind: "none"}` is open the same way. A required brand
would close it at the cost of a marker property on every node.

## What I would change in the spec

- **D1:** add this as a third option, and prefer it over both. "A command
  carries only data. The only mapper is a message constructor made by the
  core, which is a function to the type checker and its tag template to the
  runtime." It meets F3 and the acceptance test's "no function appears in any
  command" literally, keeps Elm-style's types, and needs no discipline for Q2.
- **D2:** with this D1, identity is structural equality of request plus route,
  no keys. Whether equal requests on different routes share one source is a
  separate choice the spec should make (this spike: no; Elm-style: yes).
- **F6:** "`map`, `batch` and `none`, where `map` takes a message constructor."
- **F2:** add "A variant used to route replies or child messages carries its
  payload in `value`", since the envelope is now the core's.

## Not tested

- Workers, and serializing a command across a real `postMessage` (only
  `structuredClone` was run).
- Programs 2 and 3; the Effect flavor; D3 failure policy.
- Three or more levels; large unions; compile time.
- Editor hover text, as opposed to `tsc` output.
- The no-`Msg` constructor form `variant("Step")<number>()`.
- A request with a `$` field, which `leaves` would misread as a node; the
  runtime should reserve `$` or wrap leaves.

[`src/tea.ts`]: src/tea.ts
[`src/counter.ts`]: src/counter.ts
[`src/panel.ts`]: src/panel.ts
[`src/app.ts`]: src/app.ts
[`src/keyed.ts`]: src/keyed.ts
[`src/errors.ts`]: src/errors.ts
[`test/data.test.ts`]: test/data.test.ts
[`test/types.test.ts`]: test/types.test.ts
