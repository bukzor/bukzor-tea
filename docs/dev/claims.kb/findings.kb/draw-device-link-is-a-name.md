---
label: DRAW_DEVICE_LINK
standing: bare
verify: |
  (cd spikes/integrated-typescript && pnpm install --silent && pnpm exec tsc --noEmit &&
    grep -q '^export const blind' src/errors.ts && grep -q '^export const misnamed' src/errors.ts &&
    grep -q 'devices.get(canvas)?.draw(scene)' src/adapters/gpu.ts) &&
  (cd spikes/integrated-python && uv sync -q && uv run pyright &&
    ! sed -n '/def a3_draw_with_no_device/,/^def a4/p' type_checks.py | grep -q 'pyright: ignore' &&
    uv run python -I -c '
  import sys; sys.path.insert(0, ".")
  from adapters import Clock, Draw, FakeGpu, Scene, gpu_owner
  from program1 import Stepped
  from tea import NONE, Loop, Program
  def update(msg: Stepped, model: None):
      return model, Draw("nowhere", Scene(0, 0))
  gpu = FakeGpu()
  draw, _ = gpu_owner(gpu)
  loop = Loop(Program(init=(None, NONE), update=update, subscriptions=lambda m: NONE), draw, Clock().sources)
  loop.dispatch(Stepped(1))
  assert loop.error is None and gpu.devices == []
  ')
---

# A draw command reaches its device by a name only, and nothing checks that a device with that name is listed

In both languages a program that emits a draw command for a device it
never lists type-checks under the strict checker, and so does one that
draws to `"mian"` while owning `"main"` (TypeScript). The draw is
dropped without a report: the TypeScript handler looks the device up
with an optional access, and the Python handler skips a name with no live
device. The handler set and the device source come from one adapter call,
but the type checker sees them as two independent requirements, and T2
maps leaves to interpreters, not commands to the subscriptions that own
their resources.

In the Python check the program has no device subscription, a draw is
dispatched, and no error is recorded.

Evidence: [TypeScript][ts], [Python][py].

[ts]: ../../../../spikes/integrated-typescript/README.md#questions-from-the-brief
[py]: ../../../../spikes/integrated-python/README.md#the-owned-resource
