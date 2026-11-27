---
label: EFFECT_PLAIN_CONFORMANCE
standing: bare
verify: cd spikes/effect-flavor && pnpm install && pnpm test
---

# One test body passes against a plain and an Effect implementation of the same command

A store command (get and put on an in-memory map, standing in for
IndexedDB) was written twice: once with promises, once with Effect through
`fromEffect`. A single test body, run against each, passes both. That
includes the failure case: an empty key becomes a failure reply in both,
not a rejection or a throw. This is the acceptance test's "program 3 runs
once with plain handlers and once with Effect handlers", at the level of
one handler.

The round trip also holds: `fromEffect(runtime, toEffect(plain))` keeps
both the reply and the cancel. Cancel is called once and no late reply
arrives. The test uses a timer-based handler.

Not tested: IndexedDB itself, the real core runtime, and services provided
through an Effect `Layer` (only the empty layer).

Evidence: [answers 5 and 6][ef].

[ef]: ../../../../spikes/effect-flavor/README.md#answers
