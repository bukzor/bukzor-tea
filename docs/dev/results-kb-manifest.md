# Manifest: every result to persist in `claims.kb/`

Scaffolding for wave 4. Delete this file once every line below is a file.

The collections are `claims.kb/findings.kb/`, `claims.kb/decisions.kb/`
and `claims.kb/spec-amendments.kb/`; read `claims.md` and each
collection's `CLAUDE.md` before writing. Paths below are relative to
`claims.kb/`. Each line is `path` LABEL: what it says. [sources]

Source keys, each `spikes/<slug>/README.md`: FO first-order-types,
ES elm-style-types, RL runtime-loop, GR gpu-resources, EF effect-flavor,
PA prior-art, WS worker-split, PT python-types, PL python-loop,
CT constructor-tags, DR declared-routing. A `§` names a README heading.

Decision lines list their candidates after `:`; `*` marks the
front-runner, which is `standing: agent`. Every decision directory needs
its one-line `<slug>.jsonschema.yaml`, copied from
`decisions.kb/reply-routing.jsonschema.yaml`.

## Already written (the exemplars)

- `python-implementation.md` PYTHON_IMPLEMENTATION: the user's Python input.
- `decisions.kb/reply-routing.md` REPLY_ROUTING (D1): elm-style-mapper, string-tag, *constructor-tag.
- `decisions.kb/python-checker.md` PYTHON_CHECKER: *pyright-strict, mypy-strict.
- `findings.kb/`: routing-type-machinery-size, routing-error-texts,
  elm-style-mapper-equality, constructor-tag-command-data,
  constructor-tag-message-envelope, pyright-strict-typing,
  mypy-strict-typing, worker-split-boundary,
  python-route-equality-and-pickling, reconcile-and-render-per-drain,
  late-reply-guards.
- `spec-amendments.kb/`: f4-reconcile-timing, f9-late-replies,
  a2-idb-sketch-connection.

A group that writes a finding an exemplar should cite adds it to that
exemplar's `why:`: `standalone-update-inference` and
`core-node-names-collide` to `reply-routing.kb/string-tag.md`.

## Wave 4 groups

Each group owns exactly the files it lists, and may write a `why:` or a
link to any path in this manifest, written or not. The coordinator runs
the validators once every group has landed.

### G1. Routing and its types

Findings:

- `findings.kb/standalone-update-inference.md` STANDALONE_UPDATE_INFERENCE: in TypeScript a standalone `update` infers an array, not a tuple, and loses its leaf set; a `program(...)` helper fixes it in every design. [FO §Answers 1; ES §Type machinery]
- `findings.kb/tag-loses-child-id.md` TAG_CHILD_ID: `tag(k, cmd)` cannot route to a keyed child; a template (`wrap`, or a constructor with an id) can. [FO §Answers 2; CT §Answers, keyed children]
- `findings.kb/forged-node-literals.md` FORGED_NODE_LITERALS: in all three TypeScript designs a hand-written node literal (or `{}`) type-checks as a command, because the brands are optional. [FO §Answers 3; CT H1; ES §Type machinery]
- `findings.kb/cmd-sub-kind-confusion.md` CMD_SUB_CONFUSION: passing a subscription as a command is caught, after Elm-style's brands were made mutually exclusive (before that, a real T2 hole); Python's nominal `Cmd` catches it too. [FO E6; ES weaker spots; PT P8]
- `findings.kb/reply-type-on-leaf.md` REPLY_TYPE_ON_LEAF: `update` sees a reply's type only if the leaf value carries it; a phantom on the leaf and a declaration-merged registry both work in TypeScript. [FO §Answers, hypothesis 4; PT §Layout; CT §Surface]
- `findings.kb/routing-none-collapses.md` ROUTING_NONE_COLLAPSES: routing `none` must return `none`, or a no-op at depth stops equalling `none` in tests. [FO deep equality; CT mutation checks]
- `findings.kb/core-node-names-collide.md` CORE_NODE_NAMES: with string discriminants the core's `none`/`batch`/`tag` share the user's namespace and a command named `batch` is misrouted; Python routes by class and cannot collide. [RL §What I would change, F6; PL point 5; CT §Not tested, `$`]
- `findings.kb/python-dataclass-generic-variance.md` PYTHON_DATACLASS_VARIANCE: on Python 3.13 a generic dataclass's parameter is inferred invariant (`__replace__`), which rejects nested literals; clean on 3.12. [PT T3, probe]
- `findings.kb/python-reply-type-variance-hole.md` PYTHON_REPLY_VARIANCE: a handler with the wrong reply type passed until the leaf's reply type was made invariant. [PT two holes]
- `findings.kb/python-forged-handler-set.md` PYTHON_FORGED_HANDLERS: the raw `Handlers({})` constructor can claim any set; only `handler()` should be public. [PT two holes]
- `findings.kb/python-class-only-protocol.md` PYTHON_CLASS_PROTOCOL: a class-only protocol rejects lambdas in both checkers, but pyright then loses the message type. [PT constructor as tag, statically]
- `findings.kb/python-into-overload-errors.md` PYTHON_INTO_OVERLOAD: routing into the wrong class reports against the subscription overload; separate `into`/`into_sub` would fix it. [PT routing mistakes]
- `findings.kb/effect-tea-routing-is-wrap.md` EFFECT_TEA_ROUTING: effect-tea's declared routing builds the same envelope `wrap` does, written by the library from a declaration. [DR answer, §How effect-tea works]
- `findings.kb/effect-tea-size-breakdown.md` EFFECT_TEA_SIZE: 51% of effect-tea's API is composition and routing, most of it the cost of hiding child state from the parent. [DR §How effect-tea works, Size]
- `findings.kb/effect-tea-interpreter-typing.md` EFFECT_TEA_T2: effect-tea checks "has a `runCommand`" per program, weaker than a combined handler-set check. [DR required interpreters]
- `findings.kb/declared-children-port.md` DECLARED_CHILDREN_PORT: a ~140-line declared-children layer over `wrap` uses only the public API, produces the hand-written value, and its errors are one line. [DR §The port]
- `findings.kb/effect-tea-instance-numbers.md` EFFECT_TEA_INSTANCES: effect-tea tags each child start with an instance number and rejects replies to a replaced instance. [DR keyed children, failure]
- `findings.kb/elm-cmd-opacity-cost.md` ELM_CMD_OPACITY: Elm commands cannot be inspected, and testers rebuild a first-order effect type beside them. Verify by the pinned URLs. [PA §Why Elm's Cmd is opaque; PA answer 2]

Decisions:

- `decisions.kb/reply-type-carrier.md` REPLY_TYPE_CARRIER (waits on REPLY_ROUTING): *leaf-phantom, reply-registry (argued: a global namespace where same-named adapters collide silently; untested). [FO hypothesis 4]
- `decisions.kb/node-brand.md` NODE_BRAND: required-brand, optional-brand (accept the hole); no front-runner until someone measures what a runtime marker costs. [FO 3; CT H1; first-order and constructor-tags handoff open questions]
- `decisions.kb/core-node-namespace.md` CORE_NODE_NAMESPACE (waits on REPLY_ROUTING; moot in Python): namespaced-types (`tea/batch`), reserved-key (`$`), wrapped-leaves. [RL F6; CT §Not tested]
- `decisions.kb/child-routing-declaration.md` CHILD_ROUTING_DECLARATION: hand-routes-only, *declared-children-adapter (an adapter over `wrap`, own-name clash a compile error as in effect-tea's `NoClash`), hidden-child-state (effect-tea's whole model). [DR]
- `decisions.kb/stale-child-replies.md` STALE_CHILD_REPLIES (waits on CHILD_ROUTING_DECLARATION): instance-field, no-instance. [DR keyed children, §What I would change]

Amendments:

- `spec-amendments.kb/t3-program-helper.md` T3_PROGRAM_HELPER: T3 requires the core to export a `program(...)` helper for TypeScript. [FO; ES]

### G2. The loop, failure and the Effect flavor

Findings:

- `findings.kb/sync-drain-swallows-update-bugs.md` SYNC_DRAIN_SWALLOWS: a synchronous drain runs `update` inside the replying adapter's stack, so `.then(reply).catch(fallback)` swallows an `update` bug completely; same in Python. Refutes half of hypothesis 8. [RL hypothesis 8; PL point 2]
- `findings.kb/throw-leaves-loop-stale.md` THROW_LEAVES_STALE: with no policy, a throw leaves the model at its last good value, later messages stuck, no reconcile or render; refutes hypothesis 6 as stated. [RL hypothesis 6]
- `findings.kb/fail-stop-cost.md` FAIL_STOP_COST: fail-stop with a recorded error is 4 lines plus 3 to resurface it, catches throws from every callback, and stops sources started before a failed start (TypeScript leaked them, untested). [PL §Failure (D3)]
- `findings.kb/handler-sync-reply-before-cancel.md` SYNC_REPLY_BEFORE_CANCEL: a handler that replies synchronously does so before its cancel is assigned, a temporal-dead-zone error in TypeScript and `NameError` in Python. [RL two bugs; ES §Not tested; PL cancel]
- `findings.kb/observe-hook-replay.md` OBSERVE_REPLAY: one `observe({msg, before, after, cmd})` hook suffices to rebuild the final model from logged messages. [RL Q3]
- `findings.kb/effect-a3-compiles.md` EFFECT_A3_COMPILES: A.3 compiles verbatim on Effect 3.22.5 and with one rename (`Effect.callback`) on 4.1.6. [EF 1, 8]
- `findings.kb/effect-cancellation-finalizers.md` EFFECT_CANCEL: cancel interrupts the fiber and runs finalizers, synchronously on v4 and a tick later on v3. [EF 2]
- `findings.kb/effect-never-error-type.md` EFFECT_NEVER_ERROR: the `never` error type rejects unmapped failures with readable errors. [EF 3]
- `findings.kb/effect-defects-swallowed.md` EFFECT_DEFECTS_SWALLOWED: a throw inside an Effect handler kills the fiber silently and the command never completes; a ~10-line observer rethrows it. Refutes hypothesis 6 for the Effect flavor. [EF 3]
- `findings.kb/effect-plain-conformance.md` EFFECT_PLAIN_CONFORMANCE: one test body passes against a plain and an Effect implementation of the same command, and the `toEffect`/`fromEffect` round trip keeps reply and cancel. [EF 5, 6]
- `findings.kb/effect-plain-bundle.md` EFFECT_PLAIN_BUNDLE: the plain bundle holds no Effect code (257 bytes) unless a plain-path module uses Effect at module level (56.7 kB). [EF 7]
- `findings.kb/python-closure-late-binding.md` PYTHON_LATE_BINDING: a transliterated per-command closure in a Python loop shares the last command's variables; ruff B023 catches it, pyright does not. [PL point 1]
- `findings.kb/python-thread-affinity.md` PYTHON_THREAD_AFFINITY: a reply from a foreign thread runs `update` on that thread; a 5-line owner check plus adapter marshalling fixes it, and no lock is needed. [PL point 3]
- `findings.kb/python-context-manager-handle.md` PYTHON_HANDLE: `with Loop(...) as h` stops on exit and re-raises a swallowed error there. [PL cancel, stop, and the handle]
- `findings.kb/python-cancel-return-type.md` PYTHON_CANCEL_TYPE: `asyncio.Task.cancel` returns `bool`, so `Cancel` must return `object` to fit. [PL point 4]
- `findings.kb/effect-tea-no-cancellation.md` EFFECT_TEA_NO_CANCEL: effect-tea's commands cannot be cancelled; every reply arrives and `update` decides. [DR failure and late replies]
- `findings.kb/prior-art-failure-policies.md` PRIOR_ART_FAILURE: redux-loop rethrows, effect-tea ends the run, Hyperapp propagates, Elm cannot express it. [PA table D3, verified rows only]
- `findings.kb/prior-art-dispatch-and-stop.md` PRIOR_ART_DISPATCH: Raj and Hyperapp dispatch re-entrantly, Elm queues, and both drop post-stop messages. [PA hypotheses 8, 9]
- `findings.kb/prior-art-sync-reads.md` PRIOR_ART_SYNC_READS: Elm makes reads commands or tasks; Hyperapp and Raj read directly; Elm's `Random.Generator` is a pure value. Keep only the verified parts. [PA §Synchronous reads]

Decisions:

- `decisions.kb/failure-policy.md` FAILURE_POLICY (D3): *fail-stop (stop, record, re-raise outside the adapter's stack; covers the Effect defect observer and Python's re-raise on exit), stale-continue, failure-as-message. [RL; PL; EF 3; PA]
- `decisions.kb/dispatch-synchrony.md` DISPATCH_SYNCHRONY (waits on FAILURE_POLICY): *sync-drain (also removes `queueMicrotask` from F7), microtask-drain. [RL hypothesis 8; PL point 2; PA]
- `decisions.kb/command-cancellation.md` COMMAND_CANCELLATION: *cancel-functions (the spec's), no-cancel (effect-tea's). [DR; WS; EF 4]
- `decisions.kb/sync-reads.md` SYNC_READS (D4): *read-command (the synchronous reply already enqueues into the running drain), seed-in-model. Evidence is thin; say so. [RL ordering; PA]
- `decisions.kb/python-handle.md` PYTHON_HANDLE_START: start-in-constructor, start-in-enter; no front-runner. Also whether an `on_error` hook is needed beside re-raise on exit. [PL; python-loop handoff open questions]

Amendments:

- `spec-amendments.kb/a1-cancel-return-type.md` A1_CANCEL_TYPE: `Cancel` returns `unknown` (TypeScript) or `object` (Python). [PL point 4]
- `spec-amendments.kb/a3-effect-version.md` A3_EFFECT_VERSION: name the Effect major; v4 spells `Effect.async` as `Effect.callback`. [EF 1, 8]
- `spec-amendments.kb/a3-teardown-timing.md` A3_TEARDOWN_TIMING: promise no synchronous teardown. [EF 2]
- `spec-amendments.kb/p5-flavor-package-rules.md` P5_FLAVOR_RULES: the flavor package has no module-level Effect use, and its peer range names one major. [EF 7, 8]
- `spec-amendments.kb/q2-test-interpreter.md` Q2_TEST_INTERPRETER: the core ships a small test interpreter (`simulate`, `perform`) that routes fake replies end to end. [ES Q2; PT §Layout]

### G3. Subscription identity and what counts as data

Findings:

- `findings.kb/json-key-identity.md` JSON_KEY_IDENTITY: a 6-line sorted-JSON key gives structural identity, and misidentifies `NaN`, `-0`, `Date`, `Map`, functions, `BigInt` and `undefined` fields. [RL hypothesis 5]
- `findings.kb/route-in-identity.md` ROUTE_IN_IDENTITY: with the route in the identity, two children on the same source get two instances, and two identical routed subscriptions collapse to one. [RL hypothesis 5; CT what this gives up]
- `findings.kb/request-identity-shared-source.md` REQUEST_IDENTITY_SHARED: identity by the request alone, with no keys, serves equal requests from one source and fans replies out to each mapper; refutes the spec's "explicit keys are mandatory". [ES §Subscription identity without keys]
- `findings.kb/elm-loop-keyed-identity.md` ELM_LOOP_KEYED: the runtime-loop's Elm-style variant used keys, which collapse silently on a clash, and must refresh mappers at each reconcile. [RL Elm-style branch]
- `findings.kb/structured-clone-behaviour.md` STRUCTURED_CLONE: what `postMessage` does to functions, symbols, classes, errors, getters, `undefined`, `Date`/`Map`/`Set`/`bigint` and transfers. [WS §What structured clone does]
- `findings.kb/json-key-after-clone.md` JSON_KEY_AFTER_CLONE: a JSON key is wrong for cloned values: different `Set`s share a key, reordered fields do not. [WS §Who diffs subscriptions]
- `findings.kb/python-value-identity-hazards.md` PYTHON_VALUE_IDENTITY: frozen dataclasses are their own keys; `list`/`dict` fields raise unhashable, `NaN` restarts every reconcile, and `1 == 1.0 == True`. [PT §Q2 and D2; PL §Identity]
- `findings.kb/prior-art-subscription-identity.md` PRIOR_ART_SUB_IDENTITY: every working library diffs a data part and replaces the function part; Hyperapp's positional array is the documented gotcha. [PA §Subscription identity and its bugs]
- `findings.kb/effect-tea-subscription-keys.md` EFFECT_TEA_SUB_KEYS: effect-tea compares keys by `Equal`, does not share equal keys across children, and drops messages from a stopped generation. [DR subscriptions]

Decisions:

- `decisions.kb/subscription-identity.md` SUBSCRIPTION_IDENTITY (D2; waits on REPLY_ROUTING): keyed, request-shared (Elm-style's), *request-and-route. The brief's "do equal subscriptions on different routes share one source" is this decision. [ES; RL; CT; DR; PA]
- `decisions.kb/data-value-domain.md` DATA_VALUE_DOMAIN (waits on SUBSCRIPTION_IDENTITY): *json-safe-values (Python: hashable frozen values; reject loudly rather than document), cloneable-values (clone-aware equality). [RL F2 and D2; WS; PT; PL; python-types handoff open questions]

### G4. Resources, rendering and the worker split

Findings:

- `findings.kb/factory-resource-leak.md` FACTORY_RESOURCE_LEAK: a closure-holding factory leaves the device alive after `stop`, because the core cannot reach it. Refutes half of hypothesis 10. [GR tests]
- `findings.kb/subscription-owned-resource.md` SUBSCRIPTION_OWNED_RESOURCE: a source that owns the device is destroyed by the core's `stop`, and reports loss and re-acquisition as its own replies without a restart. [GR tests]
- `findings.kb/draw-in-render-count.md` DRAW_IN_RENDER_COUNT: drawing in `render` gave 4 draws for 2 frames with 2 other messages; a draw command from the frame message gave 2. [GR test 2]
- `findings.kb/worker-view-latency.md` WORKER_VIEW_LATENCY: posting views from a worker adds one frame of latency by construction, with p95 3-4 ms and maxima to 21 ms in Node. [WS §View placement]
- `findings.kb/split-adapter-teardown.md` SPLIT_ADAPTER_TEARDOWN: when the worker dies without `stop`, the main-side sources keep running until the adapter tears them down. [WS §Leaks]
- `findings.kb/split-adapter-public-api.md` SPLIT_ADAPTER_PUBLIC_API: the split adapter needs only the public API, plus the list of leaf types and cloneable payloads. [WS §Does the split need anything]
- `findings.kb/prior-art-resource-homes.md` PRIOR_ART_RESOURCES: Elm keeps resources in effect managers outside the model; Hyperapp in subscription closures. [PA hypothesis 10]

Decisions:

- `decisions.kb/resource-home.md` RESOURCE_HOME: *subscription-owns (adds "resource" to Terms; the IDB connection-source variant and the device-retry policy are open points of this candidate), factory, ids-in-model, render-holds. [GR; PA]
- `decisions.kb/draw-placement.md` DRAW_PLACEMENT: *draw-command (rewrites F8's last sentence on render coalescing), draw-in-render. [GR]
- `decisions.kb/worker-split-guarantee.md` WORKER_SPLIT_GUARANTEE (F7): environment-claim, explicit-split; no front-runner. [WS; worker-split handoff open questions]

Amendments:

- `spec-amendments.kb/f8-handlers-run-in-drain.md` F8_HANDLERS_IN_DRAIN: commands reach handlers in emission order before the drain returns. [GR 3]
- `spec-amendments.kb/terms-adapters-per-run.md` TERMS_ADAPTERS_PER_RUN: a handler set may come from a per-run factory; the core keeps no state between instances. [GR 2]
- `spec-amendments.kb/addendum-split-adapter-teardown.md` SPLIT_TEARDOWN: a split adapter tears down its interpreters when the other side goes away without `stop`. [WS]

### G5. Size, and the sentences true only of JavaScript

Findings:

- `findings.kb/core-line-counts.md` CORE_LINE_COUNTS: formatted core sizes: runtime loop 153 (Prettier), Elm-style with types 224, constructor tag with types and `run` 188, Python 227 (ruff); the Python formatter alone costs about 45 lines. [RL Q1; ES §Layout; CT §Surface; PL §Q1]

Decisions:

- `decisions.kb/line-budget.md` LINE_BUDGET (Q1): formatted-lines, non-blank-lines, per-language-budget; no front-runner. [RL; PL; python-loop handoff open questions]

Amendments (each rewords one clause for both languages; cite PYTHON_IMPLEMENTATION):

- `spec-amendments.kb/f2-closed-union.md` F2_CLOSED_UNION: "a closed union of data types (tagged objects in TypeScript, classes in Python)". [PT §Spec sentences]
- `spec-amendments.kb/f7-language-neutral-environment.md` F7_ENVIRONMENT: "needs only the standard library, no event loop of its own, runs headless"; the `queueMicrotask` clause belongs to DISPATCH_SYNCHRONY. [PT; PL §F7, F8, F9]
- `spec-amendments.kb/f8-thread-confinement.md` F8_THREAD_CONFINEMENT: each instance is owned by one thread, and adapters marshal replies to it. [PL point 3, §F7, F8, F9]
- `spec-amendments.kb/f9-handle-context-manager.md` F9_CONTEXT_MANAGER: in Python the handle is also a context manager. [PL §F7, F8, F9]
- `spec-amendments.kb/t2-t3-type-check-wording.md` T2_T3_TYPE_CHECK: "a type-check error under the named checker" for "a compile error"; the checker is PYTHON_CHECKER's. [PT]
- `spec-amendments.kb/acceptance-function-wording.md` ACCEPTANCE_FUNCTION_WORDING: in Python a class is callable, so "no function appears" becomes "no closure or lambda". [PT]
- `spec-amendments.kb/acceptance-python-programs.md` ACCEPTANCE_PYTHON_PROGRAMS: programs 2 and 3 and "Node with no DOM shim" are browser-only; a Python port needs substitute programs. [PT]
- `spec-amendments.kb/p1-p2-packaging-language-neutral.md` PACKAGING_NEUTRAL: npm names, peer dependencies and bundles get Python counterparts (`bukzor-tea-<name>`, extras, no bundle criterion). [PT]
- `spec-amendments.kb/p4-p6-ecosystem-names.md` ECOSYSTEM_NAMES: Standard Schema and Effect are TypeScript ecosystem; the Python counterparts are unexamined, which the spec should say. [PT]
- `spec-amendments.kb/a1-handler-table-key.md` A1_HANDLER_KEY: A.1's handlers keyed by `type` become "keyed by leaf type (a `type` string in TypeScript, the class in Python)". [PT; PL point 5]

## For the coordinator (wave 5)

Hypothesis verdicts, for the plan's hypothesis list, which is their home
(this ledger keeps no hypothesis items):

| # | Verdict | Spikes |
|---|---|---|
| 1 | Refuted on its Q2 and F7 legs; stands only on the acceptance test's wording, which assumes the answer | ES, WS, PA |
| 2 | Held, with `wrap` as the primitive and `tag` its shorthand; constructor tags and declared routing reduce to it | FO, CT, DR |
| 3 | Split: first-order types are readable at two levels, but cost 128 recursive lines against 22 to 29, and the misspelt tag is the worst error | FO, ES, CT |
| 4 | Held, reduced: the reply type rides on the leaf, with no separate descriptor | FO, PT |
| 5 | Held, with value-domain limits in both languages; sharing across routes left open | RL, WS, PT, PL |
| 6 | Refuted as stated: the plain loop goes stale, the Effect flavor swallows defects; fail-stop proposed and built in Python | RL, EF, PL |
| 7 | Untested in code; the mechanism it needs (a synchronous reply enqueues into the running drain) holds | RL, PA |
| 8 | Half refuted: ordering needs no microtask, but `update` then runs in the adapter's stack and its bugs get swallowed | RL, PL |
| 9 | Held | RL, EF, WS, PA |
| 10 | Half held (no term for a resource), half refuted (the factory leaks; a subscription owns it) | GR, PA |

> [!DRAFT] agent-authored 2026-11-27, vetoable: fold the spec into the
> ledger after wave 5. Once decisions are ruled, the spec's Decisions
> section duplicates `decisions.kb/` and should become a pointer to it.
> With some twenty amendments queued against F, T, Q and P, the spec's
> requirements are churning, which is the signal to keep them as claims:
> a `claims.kb/design.kb/` per `Skill(llm-design-kb)`, with requirements
> and architecture rungs, where an amendment becomes an edit to one claim
> and the ruled decisions become architecture claims. Not done here.

## Judged not worth persisting

- The spikes' Surface, Layout and Reproduce sections: they index each
  spike's own files, and the README is already that index.
- Prior-art rows marked unverified in PA (Cycle.js, Elm ports, Foldkit,
  Oak, tea-effect internals, issue threads seen only as search
  snippets): nothing certifies them.
- PA's library-by-decision table as items per library: no decision needs
  a library as a unit, so its verified cells enter as topic findings,
  and the table stays in PA as the witness.
- The `exactOptionalPropertyTypes` hint, and the advice to name child
  messages distinctly: a tsconfig and a style choice, already one
  clause of ROUTING_ERROR_TEXTS.
- The plan's hypotheses as items: the plan is their home, and once
  marked they bear on no decision that the findings do not already
  carry.
- Arguments with no run behind them (a registry collision, a draw to an
  unsubscribed device, the IDB connection source, device retry storms):
  each goes in the body of the candidate it argues for, marked as
  argued.
- The Python thread race count (16000 messages, none lost): weak
  evidence by the spike's own account; at most one clause of
  PYTHON_THREAD_AFFINITY.
- Things not tested (browser workers, `variant("Step")<number>()`, two
  adapters with one `type` under the phantom, compile time): each is an
  open point of the candidate it would move, not a finding.
