/**
 * The pausable shader canvas. It reads the time at each key-down, and at each
 * frame while it runs.
 *
 * Only the clock and the help hold state, so of its parts only they are
 * machines. The keymap and the shader are a function and a class.
 */

import * as browser from "./tea/browser.ts";
import * as tea from "./tea/tea.ts";

export type Action = "toggle" | "resume" | "step" | "help";
/** An elapsed time, in whole ms. A name, not a type, as `tea.Instant` is. */
export type Duration = number;
export type Lines = readonly string[];

export class Binding {
  readonly key: browser.Key;
  readonly action: Action;
  readonly description: string;

  constructor(key: browser.Key, action: Action, description: string) {
    this.key = key;
    this.action = action;
    this.description = description;
  }
}

export type Bindings = readonly Binding[];

export const BINDINGS: Bindings = [
  new Binding(" ", "toggle", "pause or run"),
  new Binding("r", "resume", "run"),
  new Binding(".", "step", "one frame on, paused"),
  new Binding("?", "help", "this help"),
];

// 1. The keymap: a raw key-down becomes an action, or nothing.
export function keymap(bindings: Bindings, key: browser.Key): Action | null {
  return bindings.find((b) => b.key === key)?.action ?? null;
}

// 2. The pausable clock: the only part that knows about pausing.
export class Paused {
  readonly shows: Duration; // the time it reads

  constructor(shows: Duration) {
    this.shows = shows;
  }
}

export class Running {
  readonly origin: tea.Instant; // the world's time at which it read zero
  readonly shows: Duration; // the time it read at the latest reading

  constructor(origin: tea.Instant, shows: Duration) {
    this.origin = origin;
    this.shows = shows;
  }
}

export type ClockState = Paused | Running;
export type TimeAtFrame = tea.Sample<tea.Time, browser.Frame>;
export type TimeAtAction = tea.Sample<tea.Time, Action>;
export type ClockMessage = TimeAtAction | TimeAtFrame;

/** Its view is the time it reads. */
export class Clock implements tea.Machine<ClockState, ClockMessage, Duration> {
  readonly step_ms: Duration; // how far "step" moves it

  constructor(step_ms: Duration) {
    this.step_ms = step_ms;
  }

  init(): ClockState {
    return new Paused(0);
  }

  update(state: ClockState, message: ClockMessage): tea.Next<ClockState> {
    const { reading: { now }, at } = message;
    if (at === "toggle" && state instanceof Running) {
      return [new Paused(now - state.origin), []];
    } else if ((at === "toggle" || at === "resume") && state instanceof Paused) {
      return [new Running(now - state.shows, state.shows), []];
    } else if (at === "step" && state instanceof Running) {
      return [new Paused(now - state.origin + this.step_ms), []];
    } else if (at === "step" && state instanceof Paused) {
      return [new Paused(state.shows + this.step_ms), []];
    } else if (at instanceof browser.Frame && state instanceof Running) {
      return [new Running(state.origin, now - state.origin), []];
    } else {
      return [state, []];
    }
  }

  view(state: ClockState): Duration {
    return state.shows;
  }

  /** While it runs, the time at each frame. */
  subscriptions(state: ClockState): readonly tea.Subscription<TimeAtFrame>[] {
    if (state instanceof Running) {
      return [new tea.Sampled(tea.Time, browser.Frame)];
    } else {
      return [];
    }
  }
}

// 3. The shader: it is given a time, and has never heard of pausing.
/** The uniforms the shader draws from. */
export class ShaderUniforms {
  readonly time: Duration;

  constructor(time: Duration) {
    this.time = time;
  }
}

// 4. The help: open or closed, and its lines come from the keybinds.
export type HelpState = "open" | "closed";

export class Help implements tea.Machine<HelpState, Action, Lines | null> {
  readonly bindings: Bindings;

  constructor(bindings: Bindings) {
    this.bindings = bindings;
  }

  init(): HelpState {
    return "closed";
  }

  update(state: HelpState, action: Action): tea.Next<HelpState> {
    if (action === "help" && state === "open") {
      return ["closed", []];
    } else if (action === "help" && state === "closed") {
      return ["open", []];
    } else {
      return [state, []];
    }
  }

  subscriptions(_state: HelpState): readonly tea.Subscription<never>[] {
    return [];
  }

  view(state: HelpState): Lines | null {
    if (state === "open") {
      return this.bindings.map((b) => `${b.key === " " ? "Space" : b.key}  ${b.description}`);
    } else {
      return null;
    }
  }
}

// The wiring: the clock and the help side by side, the keymap before them.
export type TimeAtKeyDown = tea.Sample<tea.Time, browser.KeyDown>;
export type State = readonly [ClockState, HelpState];
export type Message =
  | TimeAtKeyDown
  | tea.Placed<0, ClockMessage>
  | tea.Placed<1, Action>;
export type Caused = tea.Placed<0, never> | tea.Placed<1, never>;

export class View {
  readonly shader: ShaderUniforms;
  readonly help: Lines | null;

  constructor(shader: ShaderUniforms, help: Lines | null) {
    this.shader = shader;
    this.help = help;
  }
}

/**
 * Its clock and its help, side by side; and the bindings its keymap looks each
 * key up in.
 */
export class Canvas implements tea.Machine<State, Message, View, Caused> {
  readonly clock: tea.Machine<ClockState, ClockMessage, Duration>;
  readonly help: Help;
  readonly bindings: Bindings;

  constructor(
    clock: tea.Machine<ClockState, ClockMessage, Duration>,
    help: Help,
    bindings: Bindings,
  ) {
    this.clock = clock;
    this.help = help;
    this.bindings = bindings;
  }

  get parts() {
    return new tea.MachinePair(this.clock, this.help);
  }

  init(): State {
    return this.parts.init();
  }

  update(state: State, message: Message): tea.Next<State, Caused> {
    if (message instanceof tea.Placed) return this.parts.update(state, message);
    const { reading: time, at: keyDown } = message;
    const action = keymap(this.bindings, keyDown.key);
    if (action === null) {
      return [state, []];
    } else {
      const atClock = new tea.Placed(0, new tea.Sample(time, action));
      const [clocked, clockOut] = this.parts.update(state, atClock);
      const [helped, helpOut] = this.parts.update(clocked, new tea.Placed(1, action));
      return [helped, [...clockOut, ...helpOut]];
    }
  }

  /** The time at each key-down, and whatever its parts hold. */
  subscriptions(state: State): readonly tea.Subscription<Message>[] {
    return [new tea.Sampled(tea.Time, browser.KeyDown), ...this.parts.subscriptions(state)];
  }

  view(state: State): View {
    const [clock, help] = this.parts.view(state);
    return new View(new ShaderUniforms(clock.value), help.value);
  }
}

// 16 ms: a frame at 60 Hz
export const CANVAS = new Canvas(
  new tea.Monitor("clock", new Clock(16)),
  new Help(BINDINGS),
  BINDINGS,
);
