---
label: EFFECT_TEA_SUB_KEYS
standing: bare
verify: >-
  R=df46d6a4134b24ff452c9c9b112654a676a9c729;
  gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/src/core.ts?ref=$R" | grep -c 'HashMap.get(active.keys, key)' &&
  gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/src/core.ts?ref=$R" | grep -c '!active.starts.has(source.generation)' &&
  gh api -H 'Accept: application/vnd.github.raw' "repos/fgaudo/effect-tea/contents/src/compose.ts?ref=$R" | grep -c 'const wrapKey = (place: Place, instance: number)'
---

# How effect-tea identifies subscriptions, read at one pinned commit

effect-tea, at commit `df46d6a`, identifies a subscription by a key the
program lists, compared with Effect's `Equal` and `Hash`, which this
source describes as by value for plain data. This was read from source
and not run.

- A key listed twice in one state is one subscription.
- Equal keys from two children are not shared. A child's key is lifted to
  an object that carries the child's name, its id and its instance number,
  so two counters that both listen to `"keydown"` hold two listeners.
- Each start gets a generation number, and a message from a stopped
  generation is dropped. That also covers a restarted child.

This is the same outcome as [ROUTE_IN_IDENTITY][route], reached by keys
and instance numbers instead of by comparing routes.

Not tested: effect-tea at runtime, and its `Equal` on plain objects,
which is taken from its guide.

Evidence: [effect-tea subscriptions][dr].

[dr]: ../../../../spikes/declared-routing/README.md#how-effect-tea-works
[route]: route-in-identity.md
