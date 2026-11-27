import assert from "node:assert/strict";
import { test } from "node:test";
import { run } from "../src/core.ts";
import { fakeGpu, settle } from "../src/fake-gpu.ts";
import { fakeRaf, frameSource } from "../src/renderer.ts";
import { gpuOwner, program, type Model, type Msg } from "../src/d-subscription.ts";

const submits = (log: string[], device: string) =>
  log.filter((l) => l === `${device}.submit`).length;

function start() {
  const fake = fakeGpu();
  const clock = fakeRaf();
  const gpu = gpuOwner({ gpu: fake.gpu, context: () => fake.context });
  const handle = run(program, {
    handlers: gpu.handlers,
    sources: { ...gpu.sources, frame: frameSource(clock.raf, clock.caf) },
  });
  return { fake, clock, handle };
}

test("update is testable by equality, draws included (Q2)", () => {
  const [model, cmds] = program.init();
  assert.deepEqual(cmds, []);
  assert.deepEqual(program.subscriptions(model), [
    { type: "gpu/device", canvas: "main", reply: "Gpu" },
  ]);
  const [ready] = program.update({ type: "Gpu", value: { kind: "ready", generation: 1 } }, model);
  const frame: Msg = { type: "Frame", value: { time: 2000 } };
  assert.deepEqual(program.update(frame, ready)[1], [
    { type: "gpu/draw", canvas: "main", scene: { angle: 2, hue: 0 } },
  ]);
  const [lost] = program.update({ type: "Gpu", value: { kind: "lost", reason: "unknown" } }, ready);
  assert.deepEqual(program.update(frame, lost)[1], []);
  // Losing the device keeps the subscription identical, so the source is not restarted.
  assert.deepEqual(program.subscriptions(lost), program.subscriptions(model));
});

test("exactly one draw per frame message, whatever else arrives", async () => {
  const { fake, clock, handle } = start();
  await settle();
  assert.equal(submits(fake.log, "device1"), 0);
  clock.tick();
  handle.dispatch({ type: "Hue", value: 0.5 });
  handle.dispatch({ type: "Hue", value: 0.7 });
  clock.tick();
  assert.equal(submits(fake.log, "device1"), 2);
  assert.ok(fake.log.includes("device1.writeBuffer 0.03200000151991844,0.699999988079071"));
  handle.stop();
});

test("loss and re-acquisition are replies of the same source", async () => {
  const { fake, clock, handle } = start();
  await settle();
  fake.loseDevice();
  clock.tick(); // a frame racing the loss: the draw reaches the dead device, harmlessly
  assert.ok(fake.log.includes("device1.afterLoss submit"));
  await settle();
  assert.equal(clock.pending(), 1, "frame source restarted after re-acquisition");
  clock.tick();
  assert.equal(submits(fake.log, "device2"), 1);
  assert.equal(fake.liveDevices(), 1);
  handle.stop();
});

test("the core's stop destroys the device: no out-of-band dispose", async () => {
  const { fake, clock, handle } = start();
  await settle();
  handle.stop();
  assert.equal(clock.pending(), 0);
  assert.equal(fake.liveDevices(), 0);
  assert.ok(fake.log.includes("context.unconfigure"));
});

test("stop during acquisition destroys the late device", async () => {
  const { fake, handle } = start();
  handle.stop();
  await settle();
  assert.equal(fake.liveDevices(), 0);
  assert.ok(fake.log.includes("device1.destroy"));
});

test("no adapter is a reply, and the source ends", async () => {
  const fake = fakeGpu();
  fake.failNextAdapter();
  const clock = fakeRaf();
  const gpu = gpuOwner({ gpu: fake.gpu, context: () => fake.context });
  const seen: string[] = [];
  const handle = run(
    { ...program, update: (m: Msg, s: Model) => (seen.push(JSON.stringify(m)), program.update(m, s)) },
    { handlers: gpu.handlers, sources: { ...gpu.sources, frame: frameSource(clock.raf, clock.caf) } },
  );
  await settle();
  assert.deepEqual(seen, [
    JSON.stringify({ type: "Gpu", value: { kind: "failed", error: "Error: no WebGPU adapter" } }),
  ]);
  handle.stop();
});
