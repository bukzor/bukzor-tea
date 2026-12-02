// The pausable shader canvas: spec/canvas/README.md.
import type { Msg, Program } from "./program.ts";

/** The commands `keys.ts` turns a key-down into, less its own `noop`. */
export type Key = "toggle" | "resume" | "step" | "help";
export type CanvasMsg = Msg<"/key", Key>;
/** The clock, in whole milliseconds. */
export type Clock = { readonly now: number };
export type Subscriptions = readonly "frames"[];
/** The uniforms the shader draws from; `time` is in whole milliseconds. */
export type View = { readonly time: number; readonly help: boolean };

export type State = {
  /** The clock reading at which the shader's time is zero. */
  readonly origin: number;
  /** `null` while running; while paused, the clock reading the frame shows. */
  readonly frozen: number | null;
  /** Whether the help overlay is open. */
  readonly help: boolean;
};

/** The route dressed as a constructor: `key("toggle")` is `Msg("/key", "toggle")`. */
export const key = (command: Key): CanvasMsg => ({ route: "/key", value: command });

const STEP_MS = 16; // one frame at about 60 Hz

export const canvas: Program<State, CanvasMsg, Clock, Subscriptions, View> = {
  // Paused at time zero; `init` cannot read the clock, so the first resume sets `origin`.
  init: [{ origin: 0, frozen: 0, help: false }, []],
  update: (state, msg, { now }) => [press(state, msg.value, now), []],
  subscriptions: (state) => (state.frozen === null ? ["frames"] : []),
  view: (state, { now }) => ({ time: (state.frozen ?? now) - state.origin, help: state.help }),
};

function press(state: State, key: Key, now: number): State {
  const { frozen, help } = state;
  switch (key) {
    case "toggle":
      return frozen === null ? { ...state, frozen: now } : resume(state, frozen, now);
    case "resume":
      return frozen === null ? state : resume(state, frozen, now);
    case "step":
      return { ...state, frozen: (frozen ?? now) + STEP_MS };
    case "help":
      return { ...state, help: !help };
  }
  // Unreachable while `key` is a `Key`; the spec's totality, for data that is not.
  return state;
}

/** Moves `origin` forward by the length of the pause, so the shader's time continues. */
function resume(state: State, frozen: number, now: number): State {
  return { ...state, origin: state.origin + now - frozen, frozen: null };
}
