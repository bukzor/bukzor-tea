// Candidate D: a subscription owns the device for as long as the program
// lists it. The source acquires, re-acquires after loss, and destroys on stop.
// Drawing is a command addressed to the subscription by an app-chosen name.

import type { Handler, Program, Source } from "./core.ts";
import { acquire, type FrameSub, type Gpu, type Scene } from "./renderer.ts";

// ---- adapter -------------------------------------------------------------

export type DeviceSub = { type: "gpu/device"; canvas: string; reply: string };
export type DeviceEvent =
  | { kind: "ready"; generation: number }
  | { kind: "lost"; reason: string }
  | { kind: "failed"; error: string };
export type DrawCmd = { type: "gpu/draw"; canvas: string; scene: Scene };

export function gpuOwner(env: { gpu: GPU; context: (canvas: string) => GPUCanvasContext }) {
  // Per-instance registry shared by the source (writer) and the handler (reader).
  const devices = new Map<string, Gpu>();

  const deviceSource: Source<DeviceSub, DeviceEvent> = (sub, reply) => {
    const context = env.context(sub.canvas);
    let stopped = false;
    let generation = 0;
    (async () => {
      while (!stopped) {
        let gpu: Gpu;
        try {
          gpu = await acquire(env.gpu, context);
        } catch (e) {
          if (!stopped) reply({ kind: "failed", error: String(e) });
          return;
        }
        if (stopped) return gpu.device.destroy();
        devices.set(sub.canvas, gpu);
        reply({ kind: "ready", generation: ++generation });
        const info = await gpu.device.lost;
        if (devices.get(sub.canvas) === gpu) devices.delete(sub.canvas);
        if (stopped) return;
        reply({ kind: "lost", reason: info.reason ?? "unknown" });
      }
    })();
    return () => {
      stopped = true;
      devices.get(sub.canvas)?.device.destroy();
      devices.delete(sub.canvas);
      context.unconfigure();
    };
  };

  const drawHandler: Handler<DrawCmd, never> = (cmd) => {
    // A draw racing a loss the program has not yet seen is dropped.
    devices.get(cmd.canvas)?.draw(cmd.scene);
  };

  return {
    handlers: { "gpu/draw": drawHandler },
    sources: { "gpu/device": deviceSource },
  };
}

// ---- program 2 -----------------------------------------------------------

export type Model = {
  gpu: "acquiring" | "ready" | { failed: string };
  angle: number;
  hue: number;
};

export type Msg =
  | { type: "Gpu"; value: DeviceEvent }
  | { type: "Frame"; value: { time: number } }
  | { type: "Hue"; value: number };

export type Cmd = DrawCmd;
export type Sub = DeviceSub | FrameSub;

const CANVAS = "main";

export const program: Program<Model, Msg, Cmd, Sub> = {
  init: () => [{ gpu: "acquiring", angle: 0, hue: 0 }, []],
  update(msg, model) {
    switch (msg.type) {
      case "Gpu": {
        const e = msg.value;
        const gpu = e.kind === "ready" ? "ready" : e.kind === "lost" ? "acquiring" : { failed: e.error };
        return [{ ...model, gpu }, []];
      }
      case "Frame": {
        const next = { ...model, angle: msg.value.time / 1000 };
        const draw: DrawCmd = {
          type: "gpu/draw",
          canvas: CANVAS,
          scene: { angle: next.angle, hue: next.hue },
        };
        return [next, next.gpu === "ready" ? [draw] : []];
      }
      case "Hue":
        return [{ ...model, hue: msg.value }, []];
    }
  },
  subscriptions: (model) => [
    ...(typeof model.gpu === "string"
      ? [{ type: "gpu/device", canvas: CANVAS, reply: "Gpu" } as const]
      : []),
    ...(model.gpu === "ready" ? [{ type: "frame", reply: "Frame" } as const] : []),
  ],
};
