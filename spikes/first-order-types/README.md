# first-order-types

**Answer: yes, the first-order design types readably, and it does so with no
annotation beyond the model and message types.** Hypotheses 2 and 3 held:
`tag` routes replies and child messages at every depth, and T2 catches a
missing adapter at `run` with a one-line error. Hypothesis 4 held in a reduced
form: the reply type must ride on the command value, but there is no separate
"descriptor" concept. The leaf command is itself a `Cmd<Reply, Leaf>`. Three
findings go against the plan or the spec:

1. **`update` needs a helper to infer.** On its own, a standalone `update`
   infers an array instead of a tuple, and its leaf set is lost (E7). Written
   inside `program<Model, Msg>()({...})`, it needs nothing more. So T3 holds
   only if the core ships that curried helper, or the user annotates the leaf
   set.
2. **`tag` alone is not enough for a list of children.** `{type, value}` loses
   the child's id. `wrap({type: "Counter", id}, cmd)` produces
   `{type, id, value}` and covers the case, with `tag(k, c)` as
   `wrap({type: k}, c)` (`src/keyed.ts`). `wrap` is the better primitive.
3. **The phantom types are "weak", so `{}` passes as any `Cmd`.** Every type
   parameter sits on an optional property that never exists at runtime, and
   TypeScript accepts an empty object for an all-optional type. A forged
   descriptor (`{type: "random/int", min, max}` without `cmd()`) is rejected,
   but `{}` is not. A required brand would close the hole, at the cost of a
   marker property on every runtime value.

## Surface

`src/tea.ts` (128 lines, types plus trivial data constructors, `run`
declared):

- `Desc<R>`: an adapter's leaf, `interface RandomInt extends Desc<number> {type: "random/int"; ...}`
- `cmd(d)` / `sub(d)`: lift a leaf to `Cmd<R, D>` / `Sub<R, D>`
- `none`, `batch(...)`, `tag(k, n)`, `wrap(into, n)`: shared by commands and
  subscriptions, with the kind kept apart by a phantom (E6)
- `Handlers<L>` / `Sources<L>`: the required interpreter set, keyed by `type`
- `program<Model, Msg>()({init, update, subscriptions})`, `run(program, {handlers, sources})`

Acceptance program 1: `src/counter.ts` (keydown moves the count, "R" issues
`tag("Step", randomInt(1, 10))`), inside `src/panel.ts`, inside `src/app.ts`.
`src/main.ts` runs it with handlers combined from two adapters (F10).
`src/inferred.ts` asserts that every level infers exactly
`[RandomInt, KeydownSub]`.

## Answers to the brief

**Annotations.** None beyond `program<Model, Msg>()` in any of the four
programs. The `switch` in `update` narrows without help, and a mixed `batch`
infers the union of its messages (`src/inferred.ts`).

**Missing handler or source, combined from two adapters (T2, F10).** A compile
error at `run`, and the most readable error in the spike:

```
E1: Property '"random/int"' is missing in type '{}' but required in type 'Handlers<RandomInt>'.
E2: Property 'keydown' is missing in type '{}' but required in type 'Sources<KeydownSub>'.
```

**Parent forgets a child message (T1).**

```
E3: Type '(msg: Msg, model: Model) => [Model, Cmd<never, never> & Sub<never, never>] | undefined'
      is not assignable to type '(msg: Msg, model: Model) => readonly [Model, Cmd<Msg, never>]'.
    ... Type 'undefined' is not assignable to type 'readonly [Model, Cmd<Msg, never>]'.
    error TS7030: Not all code paths return a value.
```

Tolerable, but it names the whole `update` rather than the missing case. A
`default: return absurd(msg)` would point at the case. That is the user's
style choice (F11), so the core cannot require it.

**Wrong tag.** The error lands on the `update:` property, 9 levels deep, but
the last line says exactly what is wrong:

```
E4: Type '(msg: Msg, model: Model) => ... | [{ counter: Model; }, Cmd<{ type: "Countr"; value: Msg; }, RandomInt>]'
      is not assignable to type '(msg: Msg, model: Model) => readonly [Model, Cmd<Msg, RandomInt>]'.
    ...
        Type 'Cmd<{ type: "Countr"; value: Msg; }, RandomInt>' is not assignable to type 'Cmd<Msg, RandomInt>'
          with 'exactOptionalPropertyTypes: true'. Consider adding 'undefined' to the types of the target's properties.
          ...
                Type '"Countr"' is not assignable to type '"Counter"'.
```

Two kinds of noise. The `exactOptionalPropertyTypes` hint is wrong advice that
the phantoms cause. Without that flag the hint goes away, but `Msg` is then
printed in full. Forgetting to wrap at all (E5) is worse, because both message
types are named `Msg`:

```
E5: ... Type 'import(".../tea").Cmd<import(".../spikes...' is not assignable to type 'import(".../tea").Cmd<...'.
      Two different types with this name exist, but they are unrelated.
      Type 'import(".../counter").Msg' is not assignable to type 'import(".../panel").Msg'.
      ...
                Type '"Key"' is not assignable to type '"Counter"'.
```

"Two different types with this name exist" is misleading, but the last line
is still correct. Naming child messages distinctly (`CounterMsg`) would avoid
it. The full text of every error is reproduced by the command below.

**Subscription used as a command (E6)** is caught by the kind phantom, with a
short message:
`Type 'Sub<{ type: "Key"; value: Key; }, KeydownSub>' is not assignable to type 'Cmd<Msg, KeydownSub>' ... Type '"sub"' is not assignable to type '"cmd"'.`

**The `{type, value}` envelope.** Fine for replies (`{type: "Step", value: 4}`)
and for one child. Three levels of nesting produce
`{type: "Panel", value: {type: "Counter", value: {type: "Key", value: key}}}`
in tests, which is verbose but mechanical. No program needed a reply shape that
`wrap` could not express. Not tested: a reply that should become one of
*several* messages depending on its value (for example `ok` and `error`). Under
this design that is decoded in `update`, not routed.

**Hypothesis 4.** Some type-level carrier of the reply is needed, because a
bare `{type: "random/int"}` has no reply type for `update` to see. There are
two working carriers:

- *Phantom on the leaf* (main design): `interface RandomInt extends Desc<number>`.
  It is local, it needs no globals, and one type drives both `update` and
  `Handlers<L>`.
- *Registry* (`src/registry/`): adapters augment `interface Replies {"random/int": number}`
  with `declare module`. It works (R1), but it is a global type namespace, so
  two adapters that pick the same `type` collide silently. It is also a second
  place to keep in sync with the handler.

I would keep the phantom. A.1's `Handler<C, R>` stays as it is, and
`Handlers<L>` derives `R` from the leaf.

**Deep equality (Q2).** It holds. `test/update.test.ts` compares `update`'s
output against
`[model0, tag("Panel", tag("Counter", tag("Step", randomInt(1, 10))))]` with
`deepStrictEqual`, and checks that routes and payloads change the result.
`wrap` of `none` returns `none`, so a no-op at any depth equals plain `none`.
Without that, tests would have to spell out the path. A deliberately wrong tag
gives a readable diff (`+ type: 'Counter'` / `- type: 'Countr'`).

## Reproduce

```sh
cd spikes/first-order-types && pnpm install
pnpm exec tsc --noEmit && pnpm test          # clean; 4 tests pass
# The full error texts: compile a copy with the expect-error directives removed.
rm -r trash/noexpect; cp -r src trash/noexpect &&
  sed -i 's|// @ts-expect-error \(E[0-9]\)|// \1|' trash/noexpect/errors.ts &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["noexpect"]}' > trash/tsconfig.noexpect.json &&
  pnpm exec tsc --noEmit -p trash/tsconfig.noexpect.json
```

TypeScript 5.9.3. The tsconfig is strict, with `exactOptionalPropertyTypes`
and `noImplicitReturns`.

## What I would change in the spec

- **D1:** first-order is viable at the type level, so choose it.
- **F6:** replace "`map`" with "`wrap`" (and `tag` as its shorthand) for
  commands and subscriptions. The data form of `map` is a template merged
  with `{value}`.
- **T3:** require the core to export a `program<Model, Msg>()` helper, or
  accept that unannotated standalone `update` functions lose the leaf set.
- **A.1:** add `Desc<R>` (or a similar name) as the adapter-facing carrier of
  the reply type, along with `cmd()` and `sub()` to lift a leaf.

## Not tested

- The runtime: `run` is declared, not implemented.
- Very deep nesting or large unions, including compile time.
- Two adapters that both claim the same `type` under the phantom design. The
  mapped key would merge their handler types, and the result was not checked.
- Readability of errors in an editor's hover, as opposed to `tsc` output.
- Programs 2 and 3.
