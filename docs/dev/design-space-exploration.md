# Design-space exploration for the spec

Goal: put evidence under the open decisions in [the spec][spec] before any of
them is ruled on. Each unit is a throwaway spike in `spikes/<slug>/` whose
`README.md` states what it found. Nothing here edits the spec; rulings are the
user's.

## User inputs

> [!@bukzor] 2026-11-27, recorded sensatim: the library will probably also be
> implemented in Python, in parallel, because that is where the user reads
> code most fluently.

## Coordinator hypotheses under test

Agent-authored 2026-11-27, from a paper reading of the spec. Nothing was
compiled. Each names what would refute it.

1. **D1 is already first-order.** The acceptance test ("no function appears in
   any ... command or subscription"), Q2 (plain-equality tests) and F7 (worker)
   each exclude a command that holds a function. Refuted if an Elm-style design
   meets all three as written.
2. **One primitive does all the routing.** `tag(k, cmd)`, the data form of
   `x => ({type: k, value: x})`, covers both reply-to-message and
   child-to-parent mapping at any depth, at the price of a `{type, value}`
   message envelope dictated by the core. Refuted if a realistic program needs
   a reply shape the envelope cannot express without a function.
3. **The types are the risk, not the runtime.** T2 needs a recursive type that
   pulls leaf command tags out of nested wrappers, and T3 needs it to infer.
   Refuted in the good direction if errors stay readable at two levels of
   nesting; in the bad direction if they do not.
4. **A.1 is missing a piece.** `Handler<C, R>` ties a command to its reply only
   on the handler side; `update` needs the command value itself to carry its
   reply type (a phantom-typed descriptor the adapter exports). Refuted if
   inference works from the two function types alone.
5. **D2: structural identity over the whole tagged subscription**, no keys.
6. **D3: a throw is a defect and propagates.** Handlers are callback-style, so
   the core never sees a rejection; failures become replies inside the handler.
7. **D4: synchronous reads are plain commands.** A handler that replies
   synchronously enqueues into the drain already running.
8. **`dispatch` drains synchronously** unless a drain is running, which makes
   `queueMicrotask` unnecessary.
9. **F9 is underspecified**: a command that never replies has no completion
   signal, and replies arriving after cancel or stop have no stated fate.
10. **Resources have no home in the spec.** Program 2's GPU device and pipeline
    cannot sit in a comparable model; a closure-holding factory that returns
    handlers plus the render callback is the guess.

### Verdicts

Each is argued in the ledger, `claims.kb/`; this table only closes the list.

| # | Verdict |
|---|---|
| 1 | Refuted on its Q2 and F7 legs. It stands only on the acceptance test's wording, which assumes the answer. |
| 2 | Held, with `wrap` (a template merged with `{value}`) as the primitive and `tag` its shorthand. |
| 3 | Held in the good direction: readable at two levels, about 31 non-recursive lines of types. The misspelt tag is the one bad error. |
| 4 | Held, reduced: the reply type rides on the leaf itself, with no separate descriptor. |
| 5 | Held, with limits on which values make a sound identity. Sharing across routes is an open decision. |
| 6 | Refuted as stated: the plain loop goes stale and the Effect flavor swallows defects. Fail-stop is proposed, and built in Python. |
| 7 | Untested in code. The mechanism it needs holds: a synchronous reply enqueues into the running drain. |
| 8 | Half refuted: ordering needs no microtask, but `update` then runs in the adapter's stack and its bugs get swallowed. |
| 9 | Held. |
| 10 | Half held (the spec has no term for a resource), half refuted (the factory leaks; a subscription owns it). |

## Wave 1 (parallel, no dependencies)

- [x] [first-order types][u1] -- hypotheses 2, 3, 4
- [x] [Elm-style types][u2] -- hypothesis 1, and the honest alternative to 2
- [x] [runtime loop][u3] -- hypotheses 5 to 9, and Q1's line budget
- [x] [GPU resources][u4] -- hypothesis 10
- [x] [Effect flavor][u5] -- does Addendum A.3 compile and behave
- [x] [prior art][u6] -- how existing libraries settled D1 to D4
- [x] [worker split][u7] -- hypothesis 1's F7 leg: does a worker boundary
      exclude Elm-style commands

## Wave 2 (parallel; questions the first wave raised)

- [x] [Python types][u8] -- which of T1 to T3 survive in Python, and whether
      Python collapses D1
- [x] [Python loop][u9] -- which loop semantics rest on JavaScript facts
- [x] [constructor tags][u10] -- a hybrid of D1's branches: a tag that is a
      constructor to the types and data to the runtime
- [x] [declared routing][u11] -- effect-tea's child routing, a third data-only
      design

## Wave 3 (one unit)

- [x] [results kb design][u12] -- which `.kb/` collections under `docs/dev/`
      hold what the spikes found, with a manifest of every item

## Wave 4 (parallel; briefed from the manifest)

- [x] [routing and types][u13]
- [x] [loop, failure, Effect][u14]
- [x] [identity and data][u15]
- [x] [resources, rendering, worker][u16]
- [x] [size, and JavaScript-only sentences][u17]

## Wave 5 (parallel spikes, then the coordinator)

- [x] [integrated TypeScript][u18] -- do the front-runners compose into one
      core
- [x] [integrated Python][u19] -- the same, in Python

## Wave 6 (one unit, then the coordinator)

- [ ] [fold integration results][u20] -- bring the ledger up to date with the
      two integration spikes
- [ ] Walk the user through the open decisions for ruling, in the collections.

## After the rulings

> [!DRAFT] agent-authored 2026-11-27, vetoable: fold the spec into the
> ledger. Once decisions are ruled, the spec's Decisions section duplicates
> `claims.kb/decisions.kb/` and should point to it. With some twenty
> amendments queued against its requirements, those are better kept as
> claims too (`Skill(llm-design-kb)`), so an amendment is an edit to one
> claim.

## Success criteria

Every hypothesis above is marked held, refuted or untested by a named spike,
with a command that reproduces the evidence.
Every result worth keeping is an item in a collection under `docs/dev/`, and
every open decision is a file the user can rule on in place.

[spec]: SPEC.md
[u1]: design-space-exploration.kb/2026-11-27-001-first-order-types.md
[u2]: design-space-exploration.kb/2026-11-27-002-elm-style-types.md
[u3]: design-space-exploration.kb/2026-11-27-003-runtime-loop.md
[u4]: design-space-exploration.kb/2026-11-27-004-gpu-resources.md
[u5]: design-space-exploration.kb/2026-11-27-005-effect-flavor.md
[u6]: design-space-exploration.kb/2026-11-27-006-prior-art.md
[u7]: design-space-exploration.kb/2026-11-27-007-worker-split.md
[u8]: design-space-exploration.kb/2026-11-27-008-python-types.md
[u9]: design-space-exploration.kb/2026-11-27-009-python-loop.md
[u10]: design-space-exploration.kb/2026-11-27-010-constructor-tags.md
[u11]: design-space-exploration.kb/2026-11-27-011-declared-routing.md
[u12]: design-space-exploration.kb/2026-11-27-012-results-kb-design.md
[u13]: design-space-exploration.kb/2026-11-27-013-populate-routing-and-types.md
[u14]: design-space-exploration.kb/2026-11-27-014-populate-loop-failure-effect.md
[u15]: design-space-exploration.kb/2026-11-27-015-populate-identity-and-data.md
[u16]: design-space-exploration.kb/2026-11-27-016-populate-resources-render-worker.md
[u17]: design-space-exploration.kb/2026-11-27-017-populate-size-and-js-only.md
[u18]: design-space-exploration.kb/2026-11-27-018-integrated-typescript.md
[u19]: design-space-exploration.kb/2026-11-27-019-integrated-python.md
[u20]: design-space-exploration.kb/2026-11-27-020-fold-integration-results.md
