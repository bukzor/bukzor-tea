---
label: SUBSCRIPTION_OWNED_RESOURCE
standing: bare
verify: cd spikes/gpu-resources && pnpm install && node --test --test-name-pattern='loss and re-acquisition|core.s stop destroys|stop during acquisition' test/d-subscription.test.ts
---

# A source that owns the device is cleaned up by the core's own `stop`

A source that acquires the GPU device itself, destroys it in its stop
function, and replies `ready`, `lost` and `failed` as ordinary replies
needs nothing new from the core. The core's `stop` destroys the device
(no live device afterwards), a device that arrives after `stop` is
destroyed too, and a lost device is re-acquired by the same source
without a restart.

The restart is avoided because a `lost` reply leaves the subscription
description unchanged, so the core's reconcile sees no difference. The
program's `subscriptions(model)` is the same before and after the loss.

Tested against a fake GPU, not a real device. A draw that reaches a lost
device is a silent no-op in the fake, as the WebGPU specification says.
The source re-acquires immediately and without limit after a loss; real
adapters would need a backoff, which the spike did not build.

Evidence: [answer][answer], [tests][ev].

[answer]: ../../../../spikes/gpu-resources/README.md#answer
[ev]: ../../../../spikes/gpu-resources/README.md#evidence
