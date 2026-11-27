---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
---

# `effect-flavor`: does Addendum A.3 compile and behave?

**Parent:** <https:../design-space-exploration.md> (wave 1)

## Problem Statement

The spec's Addendum A.3 sketches an Effect flavor adapter (`fromEffect`,
`fromStream`, `toEffect`) and says outright that none of it has been compiled
and that the names must be checked against the Effect version in use. P5 and
P6 rest on these three functions being small and correct, and two acceptance
bullets rest on program 3 running identically under plain and Effect handlers.

Install the current `effect` release, copy the A.1 types and the A.3
functions into a spike, and make them compile under strict TypeScript with the
fewest changes. Then test behavior under `node --test`.

Questions to settle and report:

- What had to change from the sketches, and why? Give the final code.
- Cancellation: does calling the returned `Cancel` interrupt the fiber and run
  its finalizers, for both a handler and a stream source? Does `toEffect`
  call the plain handler's cancel when the Effect is interrupted?
- Does requiring an error type of `never` really force every failure to be
  mapped to a reply at compile time (D3)? What about defects (a thrown
  exception inside `Effect.sync`): where do they go?
- A reply after cancel: can `fromEffect` or `fromStream` still call `reply`
  once cancelled? Should the core guard against it, or the adapter?
- Round trip: lift a plain handler with `toEffect`, wrap it back with
  `fromEffect`. Is behavior preserved, including cancel?
- Write one command handler twice, plain (promises) and Effect, behind the
  same command type, and show one test body passing against both. An
  in-memory store can stand in for IndexedDB.
- P5's bundle claim: is there any way the plain build could pull in Effect,
  given how the packages would be split?
- Does the Effect version matter (the sketches say v3)? Note which you used.

**Scope (only these files):** `spikes/effect-flavor/`, this file.

## Steps

- [x] Install `effect`, copy A.1 and A.3, compile under strict TS
- [x] Cancellation, defect, reply-after-cancel, round-trip tests
- [x] Plain vs Effect store handler, one conformance body
- [x] Bundle check (esbuild) and v3 compatibility check
- [x] README, commit

## Decisions

- Used `effect` 4.1.6 (current, `latest` on npm), not v3: the brief says
  "current release". Checked v3.22.5 by hand in `trash/v3` (gitignored).
- Kept `src/effect.ts` as the sketch plus the one rename; put the defect fix in
  a separate `src/effect-defects.ts` so the sketch stays testable as written.
- `pnpm-workspace.yaml` in the spike only holds `allowBuilds: esbuild`; it is
  not a workspace root.

## Open Questions

- Defect policy for Effect handlers: rethrow (as implemented), `onDefect`
  callback, or reply with a defect message? Needs a ruling with D3.

## Final report

Checks: `pnpm exec tsc --noEmit` clean; `pnpm test` 17/17 pass. No deviations
from the brief beyond using v4. Findings, with reproduce commands, are in
`spikes/effect-flavor/README.md`. Headline: A.3 compiles with one rename
(`Effect.async` to `Effect.callback`); cancel interrupts and runs finalizers for
handlers and streams, and `toEffect` forwards interruption; round trip holds;
the `never` error type is enforced at compile time. Evidence against the spec:
defects thrown in `Effect.sync` vanish silently, so hypothesis 6 ("a throw
propagates") is false for A.3 as written; plain handlers can reply after
cancel, and sync replies precede the Cancel, so the core must guard (F9). P5
holds with separate packages and no module-level Effect use (257 B vs 95.5 kB).
