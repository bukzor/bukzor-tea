// Frame-driven program: each frame reply updates the model, and the view echoes the
// frame's timestamp so the effect side can time the round trip.
import { tag, type Program } from "./core-fo.ts";

type Msg = { type: "Frame"; value: { time: number } };
type Model = { frames: number; time: number };

export const program: Program<Model, Msg, Model> = {
  init: () => [{ frames: 0, time: 0 }, { kind: "none" }],
  update: (msg, m) => [{ frames: m.frames + 1, time: msg.value.time }, { kind: "none" }],
  subscriptions: () => tag("Frame", { type: "frame" }),
  view: (m) => m,
};
