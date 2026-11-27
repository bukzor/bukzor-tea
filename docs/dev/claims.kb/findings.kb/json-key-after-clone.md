---
label: JSON_KEY_AFTER_CLONE
standing: bare
verify: cd spikes/worker-split && pnpm install && node --test --test-name-pattern='structural key' test/clone.test.ts
---

# A JSON key is wrong for values that a clone keeps distinct

Two subscriptions holding different `Set`s get the same JSON key, because
a `Set` serializes to `{}`. And two objects with the same fields in a
different order get different keys if the key is plain `JSON.stringify`.
Both are values that structured clone keeps apart or together correctly.

This matters only if a side other than the one that holds the original
diffs subscriptions. In the worker split the core on the `update` side
does all the diffing and the interpreter side only starts and stops
instances by id, so there is one copy of each description and the problem
does not arise. It arises if the interpreter side diffs, which the spike
argued but did not build.

Evidence: [who diffs subscriptions][ws].

[ws]: ../../../../spikes/worker-split/README.md#who-diffs-subscriptions-and-d2
