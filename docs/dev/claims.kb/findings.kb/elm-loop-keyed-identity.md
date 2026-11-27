---
label: ELM_LOOP_KEYED
standing: bare
verify: cd spikes/runtime-loop && pnpm install && node --test run-elm.test.ts
---

# What the runtime-loop spike's Elm-style variant needed for keys and mappers

The runtime-loop spike built its Elm-style variant with a mandatory key on
every subscription, as the spec's D2 told it to. It then showed two
things about that choice:

- Two subscriptions that share a key collapse into one with no warning,
  and one child stops receiving its events.
- A live subscription must take the newest mapper at every reconcile.
  Otherwise it routes replies through the function it started with, which
  may have captured an old model. The test goes red when that refresh is
  removed.

The keys were the spike's assumption, not a requirement: the
[elm-style types spike][es-id] found that identity by request alone works
without them ([REQUEST_IDENTITY_SHARED][shared]). The two READMEs
therefore disagree about whether Elm-style needs keys, and the later one
is right. The mapper refresh holds either way.

Evidence: [the Elm-style branch][rl].

[rl]: ../../../../spikes/runtime-loop/README.md#answers
[es-id]: ../../../../spikes/elm-style-types/README.md#subscription-identity-without-keys
[shared]: request-identity-shared-source.md
