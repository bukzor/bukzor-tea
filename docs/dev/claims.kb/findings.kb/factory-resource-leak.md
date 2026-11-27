---
label: FACTORY_RESOURCE_LEAK
standing: bare
verify: cd spikes/gpu-resources && pnpm install && node --test --test-name-pattern='stop leaves the device alive' test/a-factory.test.ts
---

# A device held by a factory's closure outlives `stop`

When a per-run factory holds the GPU device in a closure and acquires it
through a command, the core's `stop` leaves the device alive. The core
cannot reach anything a factory holds, so only an out-of-band `dispose()`
call by the application frees it. This refutes half of the plan's
hypothesis 10, the half that guessed a factory was the resource's home.

The spike's test stops the handle and sees the frame source stopped but
one device still live, then calls `dispose()` and sees none. A factory
would need a stop hook the spec does not provide. The same spike also
shows the other half of the hypothesis holding: nothing in the spec's
Terms describes a resource, and the model cannot hold one.

Tested against a fake GPU typed by `@webgpu/types`, not a real device.

Evidence: [answer][answer], [the candidates][cand].

[answer]: ../../../../spikes/gpu-resources/README.md#answer
[cand]: ../../../../spikes/gpu-resources/README.md#candidates
