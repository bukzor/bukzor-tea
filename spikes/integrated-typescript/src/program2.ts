// Acceptance program 2, cut down: a subscription owns the (fake) device, and
// each frame message emits one draw command addressed to it by name.
import { Cmd, Sub, program, variant } from "./tea.ts";
import { device, draw, type DeviceEvent } from "./adapters/gpu.ts";
import { frame, type Frame } from "./adapters/frame.ts";

export type Model = { readonly gpu: "acquiring" | "ready" | { readonly failed: string }; readonly angle: number };
export type Msg = { readonly type: "Gpu"; readonly value: DeviceEvent } | { readonly type: "Frame"; readonly value: Frame };

const Gpu = variant<Msg>()({ type: "Gpu" });
const Framed = variant<Msg>()({ type: "Frame" });
const CANVAS = "main";

export const spinner = program({
  init: [{ gpu: "acquiring", angle: 0 }, Cmd.none],
  update: (msg: Msg, model: Model) => {
    switch (msg.type) {
      case "Gpu":
        return [{ ...model, gpu: msg.value.kind === "ready" ? ("ready" as const) : { failed: msg.value.error } }, Cmd.none];
      case "Frame": {
        const angle = msg.value.time / 1000;
        return [{ ...model, angle }, model.gpu === "ready" ? draw(CANVAS, { angle }) : Cmd.none];
      }
    }
  },
  subscriptions: (model: Model) =>
    typeof model.gpu === "object"
      ? Sub.none
      : Sub.batch(Sub.map(Gpu, device(CANVAS)), model.gpu === "ready" ? Sub.map(Framed, frame()) : Sub.none),
});
