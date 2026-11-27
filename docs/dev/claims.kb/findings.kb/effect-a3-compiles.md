---
label: EFFECT_A3_COMPILES
standing: bare
verify: >-
  cd spikes/effect-flavor && pnpm install && pnpm exec tsc --noEmit &&
  rm -rf trash/v3check && mkdir -p trash/v3check/src &&
  cp src/core-types.ts src/effect.ts trash/v3check/src/ &&
  sed -i 's/Effect\.callback/Effect.async/' trash/v3check/src/effect.ts &&
  cd trash/v3check && echo '{"private":true,"type":"module"}' > package.json &&
  pnpm add --silent effect@3.22.5 typescript@5.9.3 @types/node &&
  pnpm exec tsc --noEmit --strict --target es2022 --module nodenext
  --moduleResolution nodenext --skipLibCheck --allowImportingTsExtensions
  --types node src/effect.ts
---

# The spec's Effect adapter sketch compiles on Effect 3.22.5, and on 4.1.6 with one rename

The Effect flavor adapter in the spec's Addendum A.3 (`fromEffect`,
`fromStream`, `toEffect`) compiles verbatim under strict TypeScript against
Effect 3.22.5. Against Effect 4.1.6, the current release, one identifier
changes: `Effect.async` is now `Effect.callback`. `fromEffect`, `fromStream`,
`ManagedRuntime.runFork`, `Fiber.interrupt` and `Stream.runForEach` compile
unchanged on both.

- The spec's interface types (Addendum A.1) are used verbatim in the spike.
- The spike's test file asserts with `@ts-expect-error` that `Effect.async`
  no longer exists on 4.1.6, so `tsc` passing there proves the rename.
- The 3.22.5 half is checked here in a scratch copy: the adapter file with
  `callback` renamed back to `async`, compiled against a fresh install of
  3.22.5. Without that rename the same file fails on 3.22.5.

Other renames between the majors, from the spike's notes: v4's
`Fiber.interruptUnsafe` replaces v3's `unsafeInterruptAsFork`,
`Effect.catch` replaces `catchAll`, and `Exit.hasInterrupts` does not exist
in v3. One source file cannot span both majors.

Not tested: other 4.x minors, 4.x beta releases, and a browser.

Evidence: [answers 1 and 8][ef].

[ef]: ../../../../spikes/effect-flavor/README.md#answers
