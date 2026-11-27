// Program 2 against a fake device: one draw per frame, and the device is
// destroyed on stop, on fail-stop, and when it arrives after either.
import { test } from "node:test";
import { deepStrictEqual, equal, throws } from "node:assert/strict";
import { run, type Reply } from "../src/tea.ts";
import { gpu, type Device, type Draw } from "../src/adapters/gpu.ts";
import type { Frame, FrameSub } from "../src/adapters/frame.ts";
import { spinner } from "../src/program2.ts";

const settle = () => new Promise((r) => setImmediate(r));

const rig = () => {
  const log: string[] = [];
  let live = 0;
  let serial = 0;
  const acquire = async (): Promise<Device> => {
    await Promise.resolve();
    const id = ++serial;
    live++;
    // `draw` returns push's number: the expression-bodied draw handler passes it to the core.
    return { draw: (s) => log.push(`device${id}.draw ${s.angle}`), destroy: () => (live--, log.push(`device${id}.destroy`)) };
  };
  const ticks = new Set<Reply<Frame>>();
  const g = gpu(acquire);
  return {
    log,
    live: () => live,
    tick: (time: number) => [...ticks].forEach((t) => t({ time })),
    interp: (wrapDraw = (d: typeof g.handlers["gpu/draw"]) => d) => ({
      handlers: { "gpu/draw": wrapDraw(g.handlers["gpu/draw"]) },
      sources: {
        ...g.sources,
        frame: (_s: FrameSub, reply: Reply<Frame>) => (ticks.add(reply), () => void ticks.delete(reply)),
      },
    }),
  };
};

test("one draw per frame message, through the device the subscription owns", async () => {
  const r = rig();
  const h = run(spinner, r.interp());
  equal(h.model().gpu, "acquiring");
  await settle();
  equal(h.model().gpu, "ready");
  r.tick(1000);
  r.tick(2000);
  deepStrictEqual(r.log, ["device1.draw 1", "device1.draw 2"]);
  h.stop();
  equal(r.live(), 0); // the core's stop reached the device through the source
});

test("fail-stop destroys the device", async () => {
  const r = rig();
  const h = run(spinner, r.interp((d) => (cmd: Draw, reply: Reply<never>) => {
    if (cmd.scene.angle === 2) throw new Error("bug in draw");
    return d(cmd, reply);
  }));
  await settle();
  r.tick(1000);
  throws(() => r.tick(2000), /bug in draw/); // the frame source's reply carried it
  equal(r.live(), 0);
  deepStrictEqual(r.log, ["device1.draw 1", "device1.destroy"]);
  equal(String(h.failure()?.error), "Error: bug in draw");
});

test("a device that arrives after stop is destroyed", async () => {
  const r = rig();
  const h = run(spinner, r.interp());
  h.stop(); // before acquisition resolves
  await settle();
  equal(r.live(), 0);
  deepStrictEqual(r.log, ["device1.destroy"]);
});
