---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
---

# `gpu-resources`: where do stateful resources live?

**Parent:** <https:../design-space-exploration.md> (wave 1)

## Problem Statement

Acceptance program 2 is a frame-driven WebGPU loop in which no function
appears in the model, messages, commands or subscriptions. But a WebGPU
program is mostly long-lived opaque handles: adapter, device, pipeline,
buffers, a configured canvas context. They are acquired asynchronously, can be
lost at any time (`device.lost`), and must be destroyed on stop. The spec's
terms have no place for them. The plan's hypothesis 10 guesses a factory that
closes over the resources and returns handlers plus the render callback; that
is one option among several, and this unit is to map the options.

Lay out the candidate homes for such resources and write program 2 against at
least the two most promising, far enough to compare them. Candidates to
consider, among any others you find: a closure-holding factory; opaque handles
or ids in the model with a registry outside; everything inside the render
callback; a subscription whose source owns the device for as long as the
program wants one. No real GPU is available or needed: write against the
`@webgpu/types` declarations and test with a small fake device under
`node --test`. Invent the minimal core API you need and state it; sibling
units are exploring the real one.

Questions to settle and report:

- For each candidate: what is in the model, what crosses the boundary as
  data, and who destroys what on `stop`?
- How does each handle async acquisition, and device loss followed by
  re-acquisition? Is loss a reply, a subscription, or invisible?
- Is drawing a command, or is it `render`? F8 calls `render` only when the
  queue is empty: with one frame message per animation frame, does that give
  exactly one draw per frame?
- Does any candidate need something from the core that the spec does not
  provide (handler state, a lifecycle hook on `stop`, ordering guarantees)?
- Does the same answer serve program 3's IndexedDB connection?
- What can still be tested without a browser (Q2) under each candidate?

**Scope (only these files):** `spikes/gpu-resources/`, this file.

## Steps

- [x] Package skeleton (`@webgpu/types`, strict tsconfig, `node --test`)
- [x] Minimal core (`src/core.ts`) and fake GPU (`src/fake-gpu.ts`)
- [x] Candidate A: factory, acquire command, draw in `render`
- [x] Candidate D: subscription owns the device, draw as command
- [x] Tests: loss, re-acquisition, stop, draws per frame
- [x] README: answers, evidence, spec changes

## Decisions

- Coded A (the hypothesis) and D (subscription owns the device); B and C
  argued in the README only. B is D with runtime ids plus A's stop gap; C
  makes loss invisible and draws untestable.
- Paired A with draw-in-`render` and D with draw-as-command, since each is
  that candidate's natural style; the README notes the axes are independent.
- The fake GPU makes calls on a lost device silent no-ops, as WebGPU does,
  rather than throwing.
- TypeScript 5.9 and Node's built-in type stripping; no test framework.

## Open Questions

- Should a device source re-acquire forever after loss, or end after one loss
  and leave retry to the program? D does the former, with no backoff.
- Is "handlers run within the drain" a requirement the runtime-loop unit
  should adopt? D's in-frame draw depends on it.

## Final report

- `pnpm exec tsc --noEmit` clean; `pnpm test` 11/11 pass. Each behavioural
  assertion was seen red under a targeted mutation.
- Hypothesis 10: half held (no term for resources), half refuted (the
  factory leaks the device on `stop`; a subscription-owned device needs
  nothing new from the core). Draw-in-`render` gave 4 draws for 2 frames.
- Deviations: B and C not coded; program 3 answered by argument only.
- Findings, evidence, spec changes, untested items:
  `spikes/gpu-resources/README.md`. Code: `src/a-factory.ts`,
  `src/d-subscription.ts`; tests in `test/`.
