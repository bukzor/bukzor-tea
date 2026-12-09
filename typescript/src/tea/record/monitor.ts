/**
 * A monitor: a machine's calls, written as records while it is monitored.
 * Writing records down and replaying them is `trace.ts`'s.
 *
 * A record holds what a call was handed and gave, but never the machine's
 * state: so a machine that behaves the same, its state kept otherwise, replays
 * the same.
 */

import type { Machine, Next, Subscription } from "../core/core.ts";

/** The machine monitored as `monitor` began: `init` was called. */
export class Began {
  readonly monitor: string;

  constructor(monitor: string) {
    this.monitor = monitor;
  }
}

/** The machine monitored as `monitor` was given `message`, and caused `caused`. */
export class Updated {
  readonly monitor: string;
  readonly message: unknown;
  readonly caused: readonly unknown[];

  constructor(monitor: string, message: unknown, caused: readonly unknown[]) {
    this.monitor = monitor;
    this.message = message;
    this.caused = caused;
  }
}

/** The machine monitored as `monitor` showed `view`. */
export class Showed {
  readonly monitor: string;
  readonly view: unknown;

  constructor(monitor: string, view: unknown) {
    this.monitor = monitor;
    this.view = view;
  }
}

/** The machine monitored as `monitor` held `subscriptions`. */
export class Held {
  readonly monitor: string;
  readonly subscriptions: readonly unknown[];

  constructor(monitor: string, subscriptions: readonly unknown[]) {
    this.monitor = monitor;
    this.subscriptions = subscriptions;
  }
}

/** One call of a machine: of `init`, `update`, `view` or `subscriptions`. */
export type Record = Began | Updated | Showed | Held;

export type Sink = (record: Record) => void;

/**
 * Each monitored name, and the sink its records are written to. Python keeps
 * it in a context variable; a run here is synchronous, so a module's variable,
 * set and restored around a call, scopes it the same.
 */
let sinks: ReadonlyMap<string, Sink> = new Map();

/**
 * `body`'s result: while it runs, the monitors named `names` write their
 * records `into` the sink, and no other monitor writes.
 */
export function monitoring<T>(names: readonly string[], into: Sink, body: () => T): T {
  const outer = sinks;
  sinks = new Map(names.map((name) => [name, into]));
  try {
    return body();
  } finally {
    sinks = outer;
  }
}

/**
 * `machine`, unchanged, under the name `name`. While `name` is monitored, each
 * call of it is written to the sink as a record. That write is its one side
 * effect: it changes no result, if the sink returns. Within a run, a name is
 * one monitor's: two of one name write one stream, which neither replays.
 */
export class Monitor<State, Message, View, Caused> implements Machine<State, Message, View, Caused> {
  readonly name: string;
  readonly machine: Machine<State, Message, View, Caused>;

  constructor(name: string, machine: Machine<State, Message, View, Caused>) {
    this.name = name;
    this.machine = machine;
  }

  init(): State {
    const state = this.machine.init();
    this.write(new Began(this.name));
    return state;
  }

  update(state: State, message: Message): Next<State, Caused> {
    const next = this.machine.update(state, message);
    this.write(new Updated(this.name, message, next[1]));
    return next;
  }

  view(state: State): View {
    const view = this.machine.view(state);
    this.write(new Showed(this.name, view));
    return view;
  }

  subscriptions(state: State): readonly Subscription<Message>[] {
    const subscriptions = this.machine.subscriptions(state);
    this.write(new Held(this.name, subscriptions));
    return subscriptions;
  }

  /** Write `record` to the sink, if `name` is monitored. */
  write(record: Record): void {
    sinks.get(this.name)?.(record);
  }
}
