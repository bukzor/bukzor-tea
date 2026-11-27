# Prior art: how existing libraries settled D1 to D5

Survey date 2026-11-27. No code was written. Sources were read from raw GitHub
files (saved in `trash/`, gitignored), official docs, and Discourse/issue
threads. `[V]` = verified from a primary source I read; `[U]` = not verified
(recalled, or only seen in a search snippet). Reproduce any `[V]` source
cell with `curl -sfL <raw url>`; URLs are in the table notes.

## Answer first

1. **No library is close enough to make a new one unjustified, but one is
   close enough to study.** `@fgaudo/effect-tea` (v0.11.0, created 2026-10-16,
   1 star) has commands as plain values tested by `toEqual`, subscriptions as
   keys, and a type that demands a `runCommand` for every command type and a
   `listen` for every key. It disagrees with this spec on P5 and Q1: `effect`
   v4 is a required peer dependency of the core, and its API report is 777
   lines. [V: README, `api/effect-tea.api.md`, `package.json`; not run.]
2. **The Elm-style designs' main complaint is what D1 predicts:** `Cmd` cannot
   be compared or inspected, and everyone who wants tests re-invents a
   first-order "Effect" type beside it (elm-program-test, redux-loop's
   `simulate`, `Cmd.run` equality caveats).
3. **Nobody found ships the full first-order design with reply routing as
   data.** Closest: effect-tea (child routing by declaration, not by
   functions) and the Elm "Effect pattern". Neither is a clean precedent for
   the `tag(k, cmd)` envelope (hypothesis 2). [U for Cycle.js and Elm ports,
   which I did not get to read.]
4. **Subscription identity everywhere that works is "identity over the data
   part, swap the function part in place"**, never function equality. That
   supports D2 in either D1 branch, with keys or with structure.

## Table: library by decision

| Library | D1 (data vs function in command) | D2 (sub identity) | D3 (failure) | D4 (sync reads) | D5 (sequencing) |
| --- | --- | --- | --- | --- | --- |
| Elm | Function: `Cmd.map`/`Sub.map` wrap taggers; `Platform.map` stores `__func` [V: [Platform.js][elm-platform]] | Per effect manager. `Time` keys by interval and keeps a list of taggers [V: [Time.elm][elm-time]]; `Browser.Events` keys by node+event name [V: [Events.elm][elm-events]] | Not expressible: `Cmd msg` has no error channel; `Task x a` needs `Task.attempt` to become a message [V: Time.elm `now : Task x Posix`] | Commands: `Time.now` is a `Task`, `Random.generate` a `Cmd` [V]; runtime queues even synchronous ones ([Platform.js][elm-platform] comment "Effects must be queued!") | `Task` is in core (`Task.andThen`) [V: Time.elm uses it] |
| Hyperapp v2 | Mixed: effect = `[fn, props]` tuple; actions in props are function references [V: [index.js][hyperapp]] | Position in a fixed-size array + `fn` reference + shallow `!==` over props; function-valued props are excluded from comparison and overwritten in place [V: `patchSubs`, `shouldRestart`] | None: effect throws propagate to the dispatcher [V: `(fx[0]\|\|fx)(dispatch, fx[1])` with no catch] | No mechanism: effects read the clock themselves [V by absence] | None in core; effect chains via `dispatch` [V by absence] |
| redux-loop | Function: `Cmd.run` takes `successActionCreator`/`failActionCreator`; `Cmd.map` takes a `tagger` [V: [cmd.js][redux-loop-cmd]] | No subscriptions in the library [U] | Throw is rethrown unless `failActionCreator` given [V: `handleRunCmd`] | `Cmd.run` with `forceSync`; also `Cmd.action` [V: `handleRunCmd`, `cmdTypes`] | `Cmd.list` sequence/batch options [V: `handleParallelList` has a `batch` flag; sequencing option name U] |
| raj | Function: an effect is `dispatch => void`; no `map`/`Cmd` type [V: [raj README][raj], [index.js][raj-index]] | No subscriptions; effects return nothing, so no cancel [V: `change`] | None [V by absence] | Effect calls what it wants | None |
| elm-ts | Function: `Cmd<Msg> = Observable<Task<Option<Msg>>>`, `map(f)` [V: [Cmd.ts][elm-ts-cmd]] | `Sub` is an Observable; no identity concept, runtime owns the subscription [V: [Sub.ts][elm-ts-sub]] | "Can not fail" by type (Task, not TaskEither) [V: doc comment] | Task in Cmd | fp-ts `Task` |
| redux-saga | Effects are data descriptors `{type, payload}` but `call`/`fork` payloads carry a function [V: [io.js][saga-io]] | None; `take`/`takeEvery` forks live in a fork tree [U] | Try/catch in generator [U] | `call(Date.now)`, `select` | Generators; this is the point of the library |
| `@fgaudo/effect-tea` | First-order: command is "a value of your own type", asserted by value; no `Cmd.map` in README; children routed by declarations (`withChildren`, `forwardTo`) [V: [README][effect-tea-readme]; routing semantics U] | Subscription keys, `subscriptions: state => ReadonlyArray<Key>`, `listen: key => Subscription`; key comparison by Effect `Equal` [V: [api.md][effect-tea-api]; Equal U] | Failure becomes a message; an unarrivable message is a `defect` that kills the run [V: README "A bug is loud"] | Not found in README [U] | Effect does it inside `runCommand` |
| Foldkit, Oak, tea-effect | Command = Effect that resolves to a Message [V: [Foldkit post][foldkit] for Foldkit; Oak/tea-effect from search snippets only, U] | Foldkit: "declared as a function of the Model. The runtime diffs"; rule not stated [V quote] | not read | not read | Effect |

Raw URLs: elm-platform = `elm/core/master/src/Elm/Kernel/Platform.js`;
elm-time = `elm/time/master/src/Time.elm`; elm-events =
`elm/browser/master/src/Browser/Events.elm`; hyperapp = `jorgebucaran/hyperapp/main/index.js`;
redux-loop-cmd = `redux-loop/redux-loop/master/src/cmd.js`; raj-index =
`andrejewski/raj/master/index.js`; elm-ts = `gcanti/elm-ts/master/src/{Cmd,Sub}.ts`;
saga-io = `redux-saga/redux-saga/main/packages/core/src/internal/io.js`; all
under `https://raw.githubusercontent.com/`. effect-tea:
`gh api repos/fgaudo/effect-tea/contents/api/effect-tea.api.md`.

[elm-platform]: https://github.com/elm/core/blob/master/src/Elm/Kernel/Platform.js
[elm-time]: https://github.com/elm/time/blob/master/src/Time.elm
[elm-events]: https://github.com/elm/browser/blob/master/src/Browser/Events.elm
[hyperapp]: https://github.com/jorgebucaran/hyperapp/blob/main/index.js
[redux-loop-cmd]: https://github.com/redux-loop/redux-loop/blob/master/src/cmd.js
[raj]: https://github.com/andrejewski/raj
[raj-index]: https://github.com/andrejewski/raj/blob/master/index.js
[elm-ts-cmd]: https://github.com/gcanti/elm-ts/blob/master/src/Cmd.ts
[elm-ts-sub]: https://github.com/gcanti/elm-ts/blob/master/src/Sub.ts
[saga-io]: https://github.com/redux-saga/redux-saga/blob/main/packages/core/src/internal/io.js
[effect-tea-readme]: https://github.com/fgaudo/effect-tea
[effect-tea-api]: https://github.com/fgaudo/effect-tea/blob/main/api/effect-tea.api.md
[foldkit]: https://discourse.elm-lang.org/t/foldkit-the-elm-architecture-in-typescript-powered-by-effect/10579

## Why Elm's `Cmd` is opaque, and what it cost testing

- Official statement is thin: "Elm does not currently provide a way to inspect
  `Cmd` values to see which commands they represent." [V:
  <https://elm-program-test.netlify.app/cmds.html>]. I found no Elm core-team
  rationale for opacity itself.
- Community reasons [V: <https://discourse.elm-lang.org/t/elmer-an-elm-testing-tool/232>]:
  libraries store data in a `Cmd` however they like; `Http.send` "stores a
  function that captures the values it needs"; "any `Task` can contain a
  function if `Task.andThen` was used" (rtfeldman). So opacity is not an
  accident of `Cmd`: it is what a function inside a command does. This is
  direct evidence for hypothesis 1.
- Cost: elm-program-test's prescribed workaround is your own `Effect` type
  returned from `update`, a `perform : Effect -> Cmd Msg`, and a parallel
  `simulate : Effect -> SimulatedEffect Msg`. Allanderek complains that
  `perform` and `simulate` end up near-duplicates [V via search snippet:
  <https://allanderek.prose.sh/poor-persons-functors>; not opened].
  `SimulatedEffect.Cmd.map` takes a function, so even the simulator keeps
  Elm-style mapping [V: avh4/elm-program-test `src/SimulatedEffect/Cmd.elm`].
- Effect managers: since 0.19 only `elm`/`elm-explorations` packages may use
  them (kernel-code whitelist) [V via search summary of Evan's post
  <https://discourse.elm-lang.org/t/native-code-in-0-19/826>; post not read in
  full]. The state they hold (e.g. Time's `Processes` dict) lives outside the
  model [V: Time.elm]. Relevant to hypothesis 10.

## Has anyone shipped fully first-order?

- **effect-tea**: nearest. Commands are values you type yourself; tests
  `expect(commands).toEqual([Command.Save(...)])` [V README]. Replies: the
  handler is an Effect producing `Option<Message>` (`Execution` type in API
  report), so a reply is still turned into a message by a function inside the
  handler, which this spec also allows (D1 concerns what is in the command).
  Child routing is by declared field/id with message variants `Routed<Message>`
  [V: types in api.md; semantics not run]. It is 6 weeks old; no user
  complaints exist to learn from.
- **Elm Effect pattern** (commands first-order, reply routing still by
  closures at `perform`) [V: elm-program-test docs; the Elm Patterns page was
  a search hit only].
- **redux-saga**: effects are data but carry functions, so equality is by
  function reference [V: io.js]; its docs show `call` equality in tests [U].
- Cycle.js (request objects plus a `category` string for correlation) and Elm
  ports (JSON in and out) are plausible first-order precedents; I could not
  retrieve their docs, so [U].

## Subscription identity and its bugs

- Hyperapp: restart if the function reference differs, or any non-function prop
  differs by `!==` (shallow, not deep) [V code]. Documented gotchas [V:
  <https://github.com/jorgebucaran/hyperapp/blob/main/docs/architecture/subscriptions.md>]:
  inline subscription functions "would just reset on every state change";
  array must be "fixed size" with stable positions; destructuring `props`
  leaves stale closures; restart needs two state changes. A GitHub issue titled
  "oldSub[2] is not a function" exists [U: only seen in a search snippet].
- Elm: identity is per manager and coarse (interval; node+event name). The
  tagger/decoder is deliberately not part of identity; it is replaced
  [V code]. No bugs found; none searched for beyond the code.
- Lesson: all of them split a subscription into an identity part (data) and a
  routing part (function), and diff only the first. A first-order design
  collapses the second into data too, which is hypothesis 5. Nobody does deep
  structural equality; Hyperapp is shallow, effect-tea defers to Effect
  `Equal` [U].

## Complaints, both directions

Elm-style, which first-order would fix:
- Cannot assert on commands: redux-loop docs say "For testing sanity, always
  pass a referenceable function to a cmd" because "Functions curried or bound
  ... are not equal" [V: <https://redux-loop.js.org/docs/tutorial/Testing.html>];
  issue #137 "Improve testability of Cmd objects" has users reading "private"
  members [V via snippet, not opened].
- `Cmd.map` composition bugs: redux-loop #162 `Cmd.map(Cmd.list(...))` does not
  apply the tagger to nested creators [V via snippet; the `MAP` case in
  cmd.js maps results after the fact].
- Manual lifting of effects between reducers pushed a user off redux-loop
  [V via snippet: Hackernoon "Redux Funk"].

Against first-order (inferred, not reported by any user I found): a closed
union of command types needs a router for every nesting level, and effect-tea
needed declarative child registration plus type machinery (`Lacking`, `Present`,
`DeclaredTypes`) to make it type-check. Elm's `map` is two lines and open.
Hypothesis 3 (types are the risk) gets circumstantial support here only.

## Synchronous reads

- Commands: Elm (`Time.now` task, `Random.generate` cmd [V]); redux-loop can
  force-sync `Cmd.run` [V].
- Lighter: Elm's `Random.Generator` is a pure value; threading a seed through
  the model with `Random.step` avoids the runtime entirely [U: `step` not
  checked in the file, recalled]. Hyperapp, raj: handlers just read the clock
  [V by absence of any mechanism].

## Hypotheses against the prior art

| # | Verdict | Evidence |
| --- | --- | --- |
| 1 D1 already first-order | Supported | Function-in-command is exactly what blocks equality/inspection in Elm and redux-loop (above). |
| 2 `tag(k, cmd)` envelope | Untested | Elm and redux-loop use functions; effect-tea routes by declaration, a different data design that avoids a dictated envelope. |
| 3 Types are the risk | Weakly supported | effect-tea's 777-line API report; no readability data. |
| 4 A.1 missing a piece | Untested | effect-tea ties command to handler via a `DeclaredTypes`/`runCommand` pair, not from handler signatures alone. |
| 5 D2 structural identity | Partly supported | Everyone diffs a data part and ignores functions; none deep-compares. |
| 6 D3 throw is a defect | Supported | redux-loop rethrows unhandled; effect-tea defects; Elm's types exclude it. |
| 7 D4 sync reads are commands | Mixed | Elm yes; others (and Random's pure generator) lighter. |
| 8 `dispatch` drains synchronously | Mixed | Raj and Hyperapp dispatch re-entrantly and synchronously [V]; Elm queues effects [V comment]; no evidence on the microtask question. |
| 9 F9 underspecified | Supported | Raj `end` drops later dispatches and cancels nothing; Hyperapp sets `dispatch = id` when state is null [V]. Both silently drop post-stop messages. |
| 10 Resources have no home | Supported | Elm gives them effect managers (state outside the model); Hyperapp gives them subscription-function closures. |

## What I would change in the spec

- Add to D2: the rule "identity is the data part; routing is replaced, not
  compared" is common ground, and Hyperapp's fixed-position-array gotcha is
  the failure keys avoid.
- Add to F9: state post-stop and post-cancel replies are dropped (Raj,
  Hyperapp precedent).
- Before coding, read effect-tea's type for T2 (`Lacking`) and its child
  routing; it is the one prior attempt at this exact spec's typing problem.
- Note in D4 that a pure generator plus seed in the model is a third option.

## Not tested or not verified

Cycle.js, Elm ports, typescript-tea, tea-effect, Oak internals; redux-saga
test-equality docs; effect-tea at runtime or its subscription semantics beyond
types; any bug tracker beyond search snippets; Elm Patterns page. `trash/`
holds the fetched files.
