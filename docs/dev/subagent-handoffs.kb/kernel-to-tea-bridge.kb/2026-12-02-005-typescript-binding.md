---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md
  - spec/README.md
  - spec/canvas/README.md
  - spec/ask/README.md
  - spikes/integrated-typescript/README.md # an earlier loop: tooling and lessons, not the design
  - ../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/keys.ts # where this code is headed, with the `./app` it imports
---

# `/typescript/`: the binding the owner will use, and its replay harness

**Parent:** [the bridge plan][plan] (wave 2)

## Problem Statement

Implement `/spec/` in TypeScript: the data, a program, the loop's `start` and
`step`, a pump, the two example programs, and a harness that replays every file
under `spec/*/traces/` by the spec's procedure.

The owner's acceptance case is a keyboard problem in their app
`my-own-shadertoy`: `keys.ts` turns a key-down into a command and stops at a
`run(command)` with no body. A later wave puts the canvas example on a real
page and maps it onto that file. This unit is what that wave builds on, so
shape the pump so a browser page can supply its parts (a key adapter, a clock,
a `requestAnimationFrame` reconciler, a drawing reconciler) without touching
the core, and so that it reads naturally to the author of `keys.ts` and
`./app`. No browser code in this unit: the pump is exercised here with fakes.

A Python binding is being written in parallel by an agent who cannot see your
code; you agree only through the spec and its traces. The spec governs.
`spikes/integrated-typescript/` is a loop built for an earlier design: take its
tooling (`pnpm`, `tsc --noEmit`, `node --test` on `.ts` files) and whatever it
learned, and do not port its shape. The spikes stay untouched.

Equality is the spec's, not `===`. Types may be narrower than `Data` where that
helps the program's author; a trace still shows the data.

Where the spec is silent, ambiguous or wrong, that is this unit's most valuable
finding: say so in Open Questions, with what you chose. Do not edit `/spec/`.

**Checks:** the harness passes on every trace, and fails with the spec's report
on a trace you corrupt by hand; `tsc --noEmit` is clean under `strict`.

**Scope (only these files):** `/typescript/` (new), and this file's sections
below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
