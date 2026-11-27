# declared-routing

**Answer: effect-tea's declared routing is not a third data design. On the
wire it is the same envelope that `wrap` makes, `{_tag: <child>, id?,
instance, command | key | message}`. What differs is who writes it: the
library builds every envelope from a declaration of the children by name, so
the parent writes no routing code at all.** That half is worth taking, and it
ports without Effect as a ~140-line layer over `wrap` that uses only the
core's public API (`src/declared.ts`). The other half is the library keeping
child state where the parent cannot see it, and with it events, external
messages, outputs, `tell`, instances and the types that police them. That
half is about half of effect-tea's API and does not fit Q1. Do not take it.

Lead finding against the brief's framing: the brief and the prior-art survey
treated "routing by declaration instead of by a wrapper at each level" as a
third data-only design. The source shows it is a wrapper at each level,
applied by the library (`compose.ts:644-661`, `:1042`, `:1086`).

All effect-tea claims come from source read as text at commit `df46d6a`
(2026-11-27), fetched with `gh api .../contents/<path>?ref=df46d6a` into
`trash/effect-tea/` (gitignored). None of it was installed or run. Paths
below are relative to that repo.

## How effect-tea works

**A command's reply gets back to the child like this.**

- *Declared*: the parent names children in `withChildren({Name: child(p)})`,
  or `childWhen` or `childById(p, {ids})` (`site/guide/composition.md:13-16`,
  `:159-167`). The interpreter is part of each program, not registered at
  the edge: `runCommand: (command) => Execution<OwnMessage, R>`
  (`src/command.ts:45`). `Execution` is `Effect<Option<Message>, never, R>`
  (`:24`). So the child's interpreter already returns a *child* message. The
  reply-to-message step is a function in the program, not in the command.
- *In the command value*: data only. When a child starts it gets an instance
  number (`compose.ts:718-722`), and each child command is lifted to
  `{_tag: name, id?, instance, command}` (`:656-661`, `:721`, `:788`). The
  parent's command type is derived as its own commands plus
  `{_tag: K; instance: number; command: CommandOf<child>} & At<C[K]>`
  (`:1700-1705`).
- *At runtime*: the composed `runCommand` reads `_tag`. If it names a child,
  it calls that child's `runCommand` on the inner `command` and maps the
  reply with `wrapMessage(place, instance)` (`compose.ts:1029-1043`). The
  parent's `update` then rejects a reply whose `instance` is not the one now
  at that place (`:901-903`), and drops a message for a child that is gone
  (`site/guide/rejections-and-defects.md:51-54`).
- *Functions stored?* None in a command, a key or a message. Functions do
  live in the *declarations* (`ids`, `there`, `tell`, `listening`, and the
  child program itself: `compose.ts:1058`, `site/guide/composition.md:62-82`)
  and in the program (`runCommand`, `listen`). Declarations are static and are
  never compared, so this does not break equality.

**Required interpreters.** There is no mapped type over leaf tags, because
there is no edge registry. `WithRunCommand<C, M, R>` is
`[C] extends [never] ? object : {runCommand: RunCommand<C, M, R>}`
(`src/program.ts:18-19`), and `WithListen` follows the same pattern (`:39-40`).
So T2 becomes "a program that has commands must have a `runCommand`", checked
per program. `Lacking<P>` (`compose.ts:60-64`) re-checks a child against the
types read back from it (`ProgramChecked`, `:41-53`) and puts a sentence-named
property on the failure for the error text. `Present<T>` (`:1735-1738`) is a
cosmetic `Extract` that drops `never` fields so that hovers stay short (its
comment says that without it a consumer prints 39 types as `never`).
`DeclaredTypes` (`:1120-1143`) is the named-type bag passed to
`program<{state, message, ...}>()`. What stays open is the services `R`,
inferred and required by `start`
(`api/effect-tea.api.md:683`, `Needed<...>`). Is this simpler? It is simpler
per program but weaker than this spec's T2. Exhaustiveness *inside*
`runCommand` is the user's `switch`. Adapters from several packages (F10)
become Effect services, not a combined handler set. This spec's
`Handlers<L>` mapped type is shorter and checks the combined set directly,
so keep it.

**Subscriptions.** A program lists keys (`subscriptions: state =>
ReadonlyArray<Key>`) and `listen(key)` makes an Effect `Channel`
(`src/subscription.ts:28`, `:65`; `examples/list/stopwatch.ts:82-83`). Keys
are compared by Effect `Equal`/`Hash` in a `HashMap`, which this source
describes as by value for plain data (`src/core.ts:178-208`,
`site/guide/composition.md:70-71`). A key listed twice within one state is
one subscription (`core.ts:184-186`, `subscriptions.md:40`). Equal keys are
**not** shared across children. A child key is lifted to `{_tag, id?,
instance, key}` (`compose.ts:650-655`, `:1061`), so two counters that both
listen to `"keydown"` hold two listeners. Each start gets a generation, and a
message from a stopped generation is dropped (`core.ts:272`). That also covers
a restarted child.

**Failure and late replies.** A handler cannot fail by type (error channel
`never`, `command.ts:24`). A defect (die or throw) ends the run (`:11`,
`commands.md:32`). Commands cannot be cancelled. The reply always arrives,
and `update` decides whether it still applies (`commands.md:63-71`). After
`stop`, a flag is set first and the drain loop applies nothing more, so later
messages are dropped (`src/engine.ts:384-390`, `:482-484`). Subscription
fibers are interrupted (`:525-536`).

**Size.** I sorted the 762 declaration lines of `api/effect-tea.api.md`
(777 lines with headers) by concern. Classifier: the script in Reproduce,
with names listed by hand. Composition and routing take 385 (51%): children,
`Kept`, `Instance`, events, external messages, outputs, `tell`, `forwardTo`,
`NoClash`, `MakeParent` (39 lines alone). Effect coupling takes 145 (19%):
`start`, `Execution`, `Subscription`, services, defect classes, the
`Applied`/`Origin` hooks. The program core takes 232 (30%). In source,
`compose.ts` is 1738 of 4468 non-test lines (39%). So routing design, not
Effect, is most of the size, and most of the routing design is the cost of
hiding child state. The parent must then ask for child data through outputs,
send it data through `tell`/`external`, and hear from it through events.

**Keyed children.** Yes: `childById(p, {ids: state => state.ids})`
(`examples/list/list.ts:22`). Ids are compared by `Equal`, and the library
starts and drops rows to match (`compose.ts:750-767`). A reply carries `id`
and `instance`. An id that comes back is a new instance whose predecessor's
replies are rejected (`composition.md:170-173`). The tutorial still advises
never reusing ids, because view clicks carry no instance unless
`forwardTo(dispatch, {_tag, instance})` is used (`tutorial/3-children.md:22-23`,
`composition.md:150-155`).

## The port: `src/declared.ts`

`parent<Own, OwnMsg>()({Left: counter, Right: counter})({init, update?,
subscriptions?})` derives the parent's message union and does every `wrap`.
`byId(program, own => ids)` declares keyed children, which start and drop as
the own state lists them. The parent's model is `{own, children}`, and both
are visible and writable in its `update`, so a reset is a plain assignment
(F11). Nothing is hidden, so none of effect-tea's events, outputs or `tell`
are needed. Leaf replies still use one `tag` in the program that asks
(`tag("Step", randomInt(1, 10))`), as in the first-order design. The core
cannot know which message a number should become.

Program text, a parent with two child counters:

```ts
// declared routing (src/program1.ts)
export const pair = parent<{}>()({ Left: counter, Right: counter })({ init: [{}, none] });
```

```ts
// first-order `wrap`, written by hand (shape of spikes/first-order-types/src/panel.ts)
type Msg = { type: "Left"; value: Counter.Msg } | { type: "Right"; value: Counter.Msg };
const pair = program<{ left: Counter.Model; right: Counter.Model }, Msg>()({
  init: [{ left: c0, right: c0 }, batch(tag("Left", cc0), tag("Right", cc0))],
  update: (msg, m) => {
    switch (msg.type) {
      case "Left": { const [left, c] = counter.update(msg.value, m.left); return [{ ...m, left }, tag("Left", c)]; }
      case "Right": { const [right, c] = counter.update(msg.value, m.right); return [{ ...m, right }, tag("Right", c)]; }
    }
  },
  subscriptions: (m) => batch(tag("Left", counter.subscriptions(m.left)), tag("Right", counter.subscriptions(m.right))),
});
```

In effect-tea itself (by reading only, not compiled):
`program<{state: {}}>().withChildren({Left: child(counter), Right: child(counter)}).make({init: {state: {}}, makeModel: (_, c) => ({left: c.Left(), right: c.Right()})})`.

**Errors** (full text: Reproduce). The first-order spike's E4 and E5, a wrong
or missing `tag` reported 9 levels deep, cannot occur, because no parent
writes a tag. What remains:

```
D1: Property '"random/int"' is missing in type '{}' but required in type 'Handlers<RandomInt>'.
D2: Type '"Countr"' is not assignable to type '"Reset" | "Counter"'. Did you mean '"Counter"'?
D3: Property 'Countr' does not exist on type '{ readonly Counter: CounterModel; }'. Did you mean 'Counter'?
```

D1 is unchanged (T2 still holds at `run`, across two adapters). D2 is a
dispatch three levels deep, and D3 a model read. Each is one line. No
annotation was needed beyond `parent<Own, OwnMsg>()`, including the `ids`
callback of `byId` (`src/checks.ts`, last line).

**Tests** (`test/routing.test.ts`): app, panel and counter produce
`tag("Panel", tag("Counter", tag("Step", randomInt(1, 10))))`, deep-equal to
the hand-written first-order value. So tests and the wire format are
unchanged. Two counters route independently. Keyed rows start on `Add`, drop
on `Remove`, and a late message for a dropped row returns `[model, none]`.

## Reproduce

```sh
cd spikes/declared-routing && pnpm install
pnpm exec tsc --noEmit && pnpm test          # clean; 3 tests pass
rm -rf trash/noexpect && cp -r src trash/noexpect &&
  sed -i 's|// @ts-expect-error \(D[0-9]\)|// \1|' trash/noexpect/checks.ts &&
  printf '%s\n' '{"extends":"../tsconfig.json","include":["noexpect"]}' > trash/tsconfig.noexpect.json &&
  pnpm exec tsc --noEmit -p trash/tsconfig.noexpect.json    # prints D1-D3
# effect-tea text, pinned:
gh api -H 'Accept: application/vnd.github.raw' \
  'repos/fgaudo/effect-tea/contents/src/compose.ts?ref=df46d6a4134b24ff452c9c9b112654a676a9c729'
```

API-size split: `awk` over `api/effect-tea.api.md`, splitting at each
top-level declaration, then hand-assigned names. The size table is in
`trash/api-sizes.txt`. The category lists are my judgment: a different
assignment of `FlagsOption`, `FlagsOf` or `ProgramChecked` moves about 30
lines.

## What I would change in the spec

- **F6:** keep `wrap` as the core primitive. Add, as an adapter or an
  optional module, a declared-children combinator that writes the wraps
  (`parent`/`byId`). It needs only `wrap` and `batch` from the public API
  (P3), so it costs the core nothing against Q1's 200 lines.
- **F6, negative:** do not let the core keep child state out of the parent's
  sight. That choice is where effect-tea's size comes from, and it would add
  events, outputs and external messages to the spec.
- **F9 / D3:** effect-tea's rules agree with hypotheses 6 and 9. A defect
  ends the run, and anything after stop or from a stopped subscription is
  dropped. Its "commands cannot be cancelled" is the opposite of this spec's
  F9 (cancel functions). That is a choice to make knowingly, not one to copy.
- **D2:** decide whether equal subscriptions from two children share one
  source. effect-tea does not share them (instance in the key). Under `wrap`
  the route is part of the subscription value, so structural identity does
  not share them either, unless the core diffs leaves separately from routes.
- **Stale replies:** effect-tea's instance number fixes "an id reused after
  removal receives the old row's reply". `byId` here does not port it. It
  would be one counter in the model plus one more envelope field, and is
  worth testing if keyed children with reusable ids matter.

## Not tested

- effect-tea at runtime, its `Equal` semantics on plain objects (taken from
  its guide), and whether a missing service is a readable compile error at
  `start`.
- `parent` runtime under the real loop (`run` is declared). Own messages whose
  tag equals a child name are accepted here, and the child wins at runtime
  (`src/checks.ts` D4 comment). effect-tea refuses them (`NoClash`,
  `api.md:472-476`), and a port would need the same.
- Instance numbers, restart-on-key-change, view `forwardTo`, and child init
  commands on reset (a reset by assignment drops the child's `init` command).
- Compile time, deep or wide trees, programs 2 and 3.
