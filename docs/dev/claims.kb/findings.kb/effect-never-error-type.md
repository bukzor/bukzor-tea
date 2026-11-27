---
label: EFFECT_NEVER_ERROR
standing: bare
verify: >-
  cd spikes/effect-flavor && pnpm install && pnpm exec tsc --noEmit &&
  rm -rf trash/noexpect && mkdir -p trash/noexpect &&
  sed -e 's|// @ts-expect-error.*|//|' -e 's|\.\./src/|../../src/|' test/effect.test.ts > trash/noexpect/effect.test.ts &&
  echo '{"extends":"../../tsconfig.json","include":["."]}' > trash/noexpect/tsconfig.json &&
  (pnpm exec tsc --noEmit -p trash/noexpect || true) | grep -c "is not assignable to type 'never'" >/dev/null
---

# Requiring the Effect error type to be `never` rejects unmapped failures, with readable errors

`fromEffect` accepts only effects whose error type is `never`. An effect
that can fail, such as `Effect.fail("nope")` or `Effect.tryPromise(...)`,
is rejected at compile time, so every failure must become a reply first
(the spec's D3 for the Effect flavor).

The error messages name the problem: the argument's error type (`string`,
or `UnknownError` for a promise) "is not assignable to type 'never'". The
command removes the spike's `@ts-expect-error` markers in a scratch copy to
print them.

This catches failures in the error channel only. A throw inside
`Effect.sync` is a defect, which this check does not see
([defects are swallowed][defects]).

Evidence: [answers 3][ef].

[defects]: effect-defects-swallowed.md
[ef]: ../../../../spikes/effect-flavor/README.md#answers
