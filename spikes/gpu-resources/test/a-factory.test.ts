import assert from "node:assert/strict";
import { test } from "node:test";
import { run } from "../src/core.ts";
import { fakeGpu, settle } from "../src/fake-gpu.ts";
import { fakeRaf, frameSource } from "../src/renderer.ts";
import { gpuFactory, program, scene, type Model } from "../src/a-factory.ts";

const submits = (log: string[], device: string) =>
  log.filter((l) => l === `${device}.submit`).length;

function start() {
  const fake = fakeGpu();
  const clock = fakeRaf();
  const gpu = gpuFactory<Model>({ gpu: fake.gpu, context: fake.context }, scene);
  const handle = run(program, {
    handlers: gpu.handlers,
    sources: { ...gpu.sources, frame: frameSource(clock.raf, clock.caf) },
    render: gpu.render,
  });
  return { fake, clock, gpu, handle };
}

test("update is testable by equality (Q2)", () => {
  const [model, cmds] = program.init();
  assert.deepEqual(cmds, [{ type: "gpu/acquire", reply: "Acquired" }]);
  const [ready] = program.update({ type: "Acquired", value: { ok: true, generation: 1 } }, model);
  assert.deepEqual(program.subscriptions(ready), [
    { type: "frame", reply: "Frame" },
    { type: "gpu/lost", generation: 1, reply: "Lost" },
  ]);
  assert.deepEqual(program.update({ type: "Lost", value: { reason: "unknown" } }, ready), [
    { ...ready, gpu: { status: "acquiring" } },
    [{ type: "gpu/acquire", reply: "Acquired" }],
  ]);
});

test("render draws more than once per frame when other messages arrive", async () => {
  const { fake, clock, handle } = start();
  await settle();
  // The Acquired drain already rendered once, before any frame.
  assert.equal(submits(fake.log, "device1"), 1);
  clock.tick();
  handle.dispatch({ type: "Hue", value: 0.5 });
  handle.dispatch({ type: "Hue", value: 0.7 });
  clock.tick();
  // 2 frames, 4 draws: render runs after every drain, not every frame.
  assert.equal(submits(fake.log, "device1") - 1, 4);
  handle.stop();
});

test("loss is a subscription; re-acquisition is a command", async () => {
  const { fake, clock, handle } = start();
  await settle();
  fake.loseDevice();
  await settle();
  clock.tick();
  assert.ok(fake.log.includes("context.configure device2"));
  assert.ok(submits(fake.log, "device2") >= 1);
  assert.equal(fake.liveDevices(), 1);
  handle.stop();
});

test("stop leaves the device alive; only the out-of-band dispose frees it", async () => {
  const { fake, clock, gpu, handle } = start();
  await settle();
  handle.stop();
  assert.equal(clock.pending(), 0, "frame source stopped");
  assert.equal(fake.liveDevices(), 1, "core has no way to reach the device");
  gpu.dispose();
  assert.equal(fake.liveDevices(), 0);
});

test("stop during acquisition cancels and destroys the late device", async () => {
  const { fake, handle } = start();
  handle.stop();
  await settle();
  assert.equal(fake.liveDevices(), 0);
  assert.ok(fake.log.includes("device1.destroy"));
});
