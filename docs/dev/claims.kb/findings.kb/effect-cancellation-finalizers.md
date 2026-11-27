---
label: EFFECT_CANCEL
standing: bare
verify: >-
  cd spikes/effect-flavor && pnpm install &&
  node --test --experimental-strip-types test/effect.test.ts &&
  node --test --experimental-strip-types --test-name-pattern='cancel interrupts the fiber' test/effect.test.ts
  | grep -c 'finalizer ran synchronously inside cancel(): true' >/dev/null
---

# Cancelling an Effect handler interrupts its fiber and runs its finalizers, synchronously on Effect 4

Calling the `Cancel` that `fromEffect` or `fromStream` returns interrupts
the fiber, runs its finalizers, and no reply is made afterwards. On Effect
4.1.6 the finalizer has already run by the time `cancel()` returns,
because `runFork` runs synchronously until its first suspension. The
spike's hand check on Effect 3 found it ran a tick later; that copy is not
in the repository, so the command above shows the 4.1.6 result only.

- Lifting a plain handler with `toEffect`: interrupting the Effect calls
  the plain handler's cancel exactly once, and a normal reply never calls
  it.
- Nothing about this makes teardown timing a property to promise: it
  differs by version.

The same file's other tests show where the guarantee stops. A plain
handler that ignores its cancel still replies, so the guard against late
replies has to live in the core ([late replies][late]).

Evidence: [answers 2][ef].

[late]: late-reply-guards.md
[ef]: ../../../../spikes/effect-flavor/README.md#answers
