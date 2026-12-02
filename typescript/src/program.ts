// A TEA program, as spec/README.md states it under "A program".
import type { Data } from "./data.ts";

/** An edge-input: `value` entering the program at `route`, a path like "/key". */
export type Msg<Route extends string = string, Value extends Data = Data> = {
  readonly route: Route;
  readonly value: Value;
};

/**
 * An edge-output: asks an interpreter to act on `request`. The outcome, a
 * failure included, comes back as a `Msg` on the route `reply`; `null` wants
 * no outcome.
 */
export type Cmd<Route extends string = string> = {
  readonly request: Data;
  readonly reply: Route | null;
};

/**
 * The four parts of TEA, each function pure and total. The last argument of
 * the three functions is the level-input, sampled once per call of `step`.
 *
 * The type parameters narrow `Data` for the program's author: `M` is the
 * messages it accepts, `L` its level-input, `Subs` and `View` its two
 * level-outputs. A command's `reply` must be one of `M`'s routes.
 */
export type Program<
  State,
  M extends Msg = Msg,
  L extends Data = Data,
  Subs extends Data = Data,
  View extends Data = Data,
> = {
  readonly init: readonly [State, readonly Cmd<M["route"]>[]];
  readonly update: (
    state: State,
    msg: M,
    level: L,
  ) => readonly [State, readonly Cmd<M["route"]>[]];
  /** The level-output whose audience is the runtime: what to keep running. */
  readonly subscriptions: (state: State, level: L) => Subs;
  /** The level-output whose audience is the world. */
  readonly view: (state: State, level: L) => View;
};
