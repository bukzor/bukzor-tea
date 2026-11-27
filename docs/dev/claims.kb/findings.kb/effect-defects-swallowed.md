---
label: EFFECT_DEFECTS_SWALLOWED
standing: bare
verify: >-
  cd spikes/effect-flavor && pnpm install &&
  node --test --experimental-strip-types test/defects.test.ts
---

# A throw inside an Effect handler kills its fiber silently, and the command never completes

This refutes the plan's hypothesis 6 ("a throw is a defect and
propagates") for the Effect flavor. In the adapter as the spec's Addendum
A.3 writes it, a throw inside `Effect.sync` is a defect: the fiber dies,
`reply` is never called, and nothing is logged or thrown. The program just
never hears back.

- A ten-line variant, `effect-defects.ts`, adds a fiber observer that
  rethrows the cause from a microtask. It becomes an uncaught exception,
  as a throw in a plain handler does. It has the same three signatures, so
  it replaces the original without changing any caller.
- The test runs both variants in a child process: the original prints
  only its closing line, while the observer variant first prints the
  uncaught `Error: boom`.
- Checked on Effect 4.1.6. The spike reports the same silence on 3.22.5,
  but the observer file uses `Exit.hasInterrupts`, which 3.x lacks, and
  the 3.x copy is not in the repository.

The observer reports the defect but leaves the instance running with a
command that will never reply. Stopping the instance is a separate step
([failure policy][fp]).

Evidence: [answers 3][ef].

[fp]: ../decisions.kb/failure-policy.md
[ef]: ../../../../spikes/effect-flavor/README.md#answers
