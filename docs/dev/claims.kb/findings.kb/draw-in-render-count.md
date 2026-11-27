---
label: DRAW_IN_RENDER_COUNT
standing: bare
verify: cd spikes/gpu-resources && pnpm install && node --test --test-name-pattern='render draws more than once|exactly one draw per frame' test/a-factory.test.ts test/d-subscription.test.ts
---

# Drawing in `render` draws once per drain, not once per frame

With the same traffic, two frame messages with two other messages
between them, drawing inside `render` submitted four draws, and
emitting a draw command from the frame message's `update` case
submitted two. The spec's F8 calls `render` after every drain, and a
drain is not a frame, so a `render` that draws draws for every message.

Only the command version can be checked by plain equality in `update`
tests (Q2), since the draw appears as data. The `render` version can be
checked only through a fake GPU.

Tested with a fake frame clock and fake GPU, not a browser's
`requestAnimationFrame`.

Evidence: [answer][answer], [tests][ev].

[answer]: ../../../../spikes/gpu-resources/README.md#answer
[ev]: ../../../../spikes/gpu-resources/README.md#evidence
