// Candidate A: a factory closes over the device. Acquisition is a command,
// loss is a subscription, drawing happens in `render`.

import type { Handler, Program, Source } from "./core.ts";
import { acquire, type FrameSub, type Gpu, type Scene } from "./renderer.ts";

// ---- adapter -------------------------------------------------------------

export type AcquireCmd = { type: "gpu/acquire"; reply: string };
export type Acquired = { ok: true; generation: number } | { ok: false; error: string };
export type LostSub = { type: "gpu/lost"; generation: number; reply: string };
export type Lost = { reason: string };

export function gpuFactory<Model>(
  env: { gpu: GPU; context: GPUCanvasContext },
  scene: (model: Model) => Scene | undefined,
) {
  let current: (Gpu & { generation: number }) | undefined;
  let generation = 0;

  const acquireHandler: Handler<AcquireCmd, Acquired> = (_cmd, reply) => {
    let cancelled = false;
    acquire(env.gpu, env.context).then(
      (gpu) => {
        if (cancelled) return gpu.device.destroy();
        current?.device.destroy();
        current = { ...gpu, generation: ++generation };
        reply({ ok: true, generation });
      },
      (e) => cancelled || reply({ ok: false, error: String(e) }),
    );
    return () => void (cancelled = true);
  };

  const lostSource: Source<LostSub, Lost> = (sub, reply) => {
    let live = true;
    const gpu = current;
    if (gpu?.generation === sub.generation)
      gpu.device.lost.then((info) => live && reply({ reason: info.reason ?? "unknown" }));
    return () => void (live = false);
  };

  return {
    handlers: { "gpu/acquire": acquireHandler },
    sources: { "gpu/lost": lostSource },
    render(model: Model) {
      const s = scene(model);
      if (s && current) current.draw(s);
    },
    /** Not reachable from the core: the application must call it after `stop`. */
    dispose() {
      current?.device.destroy();
      env.context.unconfigure();
      current = undefined;
    },
  };
}

// ---- program 2 -----------------------------------------------------------

export type Model = {
  gpu:
    | { status: "acquiring" }
    | { status: "ready"; generation: number }
    | { status: "failed"; error: string };
  angle: number;
  hue: number;
};

export type Msg =
  | { type: "Acquired"; value: Acquired }
  | { type: "Lost"; value: Lost }
  | { type: "Frame"; value: { time: number } }
  | { type: "Hue"; value: number };

export type Cmd = AcquireCmd;
export type Sub = LostSub | FrameSub;

const acquireCmd: AcquireCmd = { type: "gpu/acquire", reply: "Acquired" };

export const program: Program<Model, Msg, Cmd, Sub> = {
  init: () => [{ gpu: { status: "acquiring" }, angle: 0, hue: 0 }, [acquireCmd]],
  update(msg, model) {
    switch (msg.type) {
      case "Acquired":
        return [
          {
            ...model,
            gpu: msg.value.ok
              ? { status: "ready", generation: msg.value.generation }
              : { status: "failed", error: msg.value.error },
          },
          [],
        ];
      case "Lost":
        return [{ ...model, gpu: { status: "acquiring" } }, [acquireCmd]];
      case "Frame":
        return [{ ...model, angle: msg.value.time / 1000 }, []];
      case "Hue":
        return [{ ...model, hue: msg.value }, []];
    }
  },
  subscriptions: (model) =>
    model.gpu.status === "ready"
      ? [
          { type: "frame", reply: "Frame" },
          { type: "gpu/lost", generation: model.gpu.generation, reply: "Lost" },
        ]
      : [],
};

export const scene = (model: Model): Scene | undefined =>
  model.gpu.status === "ready" ? { angle: model.angle, hue: model.hue } : undefined;
