---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../claims.md
  - ../claims.kb/decisions.md
  - ../claims.kb/decisions.kb/reply-routing.md
  - ../claims.kb/decisions.kb/reply-routing.kb/constructor-tag.md
  - ../claims.kb/decisions.kb/subscription-identity.md
  - ../claims.kb/decisions.kb/child-routing-declaration.md
  - ../claims.kb/decisions.kb/failure-policy.md
  - ../claims.kb/decisions.kb/dispatch-synchrony.md
  - ../claims.kb/decisions.kb/resource-home.md
  - ../claims.kb/decisions.kb/draw-placement.md
  - ../claims.kb/decisions.kb/line-budget.md
---

# `integrated-typescript`: do the front-runners compose into one TypeScript core?

**Parent:** <https:../design-space-exploration.md> (wave 5)

## Problem Statement

The claim ledger now holds nineteen open decisions. Most have a front-runner,
an agent's recommendation the user has not ruled on. Each front-runner was
tested alone, in a spike that invented whatever core it needed, so nobody
knows whether they fit together. Three combinations in particular have never
been built: declared children over constructor-tag routing (the port was
written over string tags); fail-stop in TypeScript (built only in Python, and
it needs some way to resurface an error outside an adapter's stack); and a
subscription-owned resource under a core with typed routing. The user is
about to rule, and "these compose" or "these two fight" is evidence they
should have first. A sibling unit is doing the same in the other language.

Build one TypeScript core that takes every front-runner at once: constructor-tag
routing; subscription identity by request and route; the reply type on the
leaf; fail-stop with a recorded error; a synchronous drain; cancel functions;
late replies dropped. Put the declared-children combinator beside it as a
separate module that uses only the core's public surface. Then write, against
that core: acceptance program 1 (a counter nested two levels deep, the
innermost issuing a command with a reply), once with hand-written routes and
once with declared children; and a cut-down program 2 in which a
subscription owns a fake device and each frame message emits one draw command.
Check with `tsc` strict and `node --test`, as the earlier spikes did.

This is a test of the recommendations, not an implementation of them. Where
two of them conflict, or one turns out worse in company than it looked alone,
that is the finding: say which decision it bears on and stop bending the code
to hide it. Read the candidate files of any decision you touch, including the
ones you are not taking, so you can tell when a rejected candidate would have
fit better.

Questions to settle and report:

- Does every front-runner survive? For each that needed changing to fit,
  what changed and why.
- Declared children over constructor tags: does the combinator still derive
  the parent's message type and write every route, and are its errors still
  one line? What does a keyed child list look like?
- Fail-stop: after a throw from `update`, from a handler, and from inside a
  reply made in an adapter's own `try`, where does the error surface and
  what state is the instance in?
- The owned resource: is it destroyed on stop and on fail-stop, and does the
  draw command's link to the device type-check, or is it only a name?
- Size: lines of the core alone and of the combinator alone, counted both
  ways the line-budget decision describes.
- Which open decisions with no front-runner (node brand, reserved node
  names, stale child replies) did the build force an answer to, and what
  answer?

**Scope (only these files):** `spikes/integrated-typescript/`, this file.

## Steps

- [x] Read required reading, the candidates touched, and the constructor-tags,
  declared-routing, runtime-loop and gpu-resources spikes
- [x] Core `src/tea.ts`: constructor tags, leaf phantom, request+route
  identity, sync drain, cancel, late-reply guards, fail-stop
- [x] Program 1 by hand routes; runtime tests
- [x] Combinator `src/declared.ts` over the public surface; program 1 declared;
  keyed list
- [x] Failure tests: `update`, handler, reply inside an adapter's `try`
- [x] Program 2 cut down: subscription-owned fake device, one draw per frame
- [x] Error texts, line counts, mutation checks, README, commit

## Decisions

- Fail-stop surfaces as a thrown error plus `failure()` on the handle, as
  the brief said ("a recorded error"). I did not add a notification hook,
  so that the gap would show; the README proposes one.
- The node shape (reserved `$`) and the optional brand come from the
  constructor-tag core. Nothing in the build pressed on either.
- Stale child replies: no instance number, as the port built it. A test
  pins the reuse hazard instead of fixing it.
- `NoInfer` on the handler and source sets: it is a type-only fix for
  inline handlers, and the T2 error text stays the same.
- The batch that drops `none` lives in the combinator, not the core, to
  keep the core to the constructor-tag spike's shape. The README
  recommends moving it into the core.

## Open Questions

- How should a TypeScript application learn of a fail-stop error that
  an adapter swallowed: an `onFailure` callback, or a microtask rethrow?
  Neither was built.
- Does a row removed and re-added within one drain keep its old source
  under request-and-route identity? I argued that it does and did not
  test it. If so, it bears on STALE_CHILD_REPLIES as well as
  SUBSCRIPTION_IDENTITY.

## Final report

`pnpm exec tsc --noEmit` is clean, `pnpm test` passes 13 of 13, and
`./mutate.sh` makes 6 of 6 mutations fail. All of it is in
`spikes/integrated-typescript/README.md`. Every front-runner survives,
and four findings go against them:

- A recorded error reaches no one in TypeScript (FAILURE_POLICY,
  DISPATCH_SYNCHRONY).
- `Cancel | void` lets a non-function through as a cancel, and under
  fail-stop the resulting `TypeError` hides the real error
  (COMMAND_CANCELLATION).
- Declared children equal hand routes only if `batch` drops `none`
  (CHILD_ROUTING_DECLARATION).
- The complete core is 266 formatted lines and 213 non-blank,
  non-comment lines, over 200 both ways (LINE_BUDGET).

Inline handlers needed `NoInfer` (T3). The combinator is 171 and 145
lines. The draw's link to its device is only a name. Deviations from the
brief: none in scope. I added `mutate.sh` as reproducible evidence.
