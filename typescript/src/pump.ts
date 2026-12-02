// The pump: the impure caller of `step`, as spec/README.md states it under "The pump".
// Each part it calls is supplied by the host, so a browser page and a test differ
// only in their parts. A page would read like this, its two reconcilers its own
// (spec/canvas/README.md, "The pump for this program"):
//
//     const app = pump(canvas, {
//       level: () => ({ now: Math.floor(performance.now()) }),
//       subscriptions: animationFrames(() => app.refresh()),
//       view: drawUniforms(gpu),
//     });
//     // keys.ts: function run(command: Key) { app.dispatch(key(command)); }
import { type Data, equal } from "./data.ts";
import { type Arrival, type Output, start, step } from "./loop.ts";
import type { Msg, Program } from "./program.ts";

/**
 * Puts one level-output in place. Called between calls of `step`, only when
 * `next` differs from `prev`, the value in place, by the spec's equality.
 * `prev` is `undefined` the first time; `next` is `undefined` when the pump
 * fails and withdraws the output.
 */
export type Reconciler<T extends Data> = (next: T | undefined, prev: T | undefined) => void;

export type Parts<L extends Data, Subs extends Data, View extends Data> = {
  /** The level-input, sampled once for each call of `step`: on a page, the clock. */
  readonly level: () => L;
  /**
   * Performs one command's `request`. `answer` appends its outcome, which the
   * loop delivers on the command's reply route, or drops if it wanted none.
   * Needed only by a program that sends commands.
   */
  readonly interpret?: (request: Data, answer: (outcome: Data) => void) => void;
  readonly subscriptions?: Reconciler<Subs>;
  readonly view?: Reconciler<View>;
  /**
   * Runs the pump's drain later, never inside the append that asked for it.
   * Default `queueMicrotask`. The drain rethrows the failure that stopped it,
   * so the failure reaches the scheduler and not the adapter that appended.
   */
  readonly schedule?: (drain: () => void) => void;
};

export type Pump<M extends Msg> = {
  /** Appends a message from outside: a key adapter, a subscription's source. */
  readonly dispatch: (msg: M) => void;
  /** Appends `null`, to recompute the level-outputs: a frame callback. */
  readonly refresh: () => void;
};

export function pump<State, M extends Msg, L extends Data, Subs extends Data, View extends Data>(
  program: Program<State, M, L, Subs, View>,
  parts: Parts<L, Subs, View>,
): Pump<M> {
  const { level, interpret, schedule = queueMicrotask } = parts;
  const subscriptions = inPlace(parts.subscriptions);
  const view = inPlace(parts.view);
  let loop = start(program);
  const queue: Arrival<M>[] = [];
  let busy = false; // a drain is scheduled or running
  let stopped = false;

  // Rule 1: whatever happens is appended; appending never calls `step`.
  const append = (arrival: Arrival<M>) => {
    if (stopped) return;
    queue.push(arrival);
    if (!busy) {
      busy = true;
      schedule(drain);
    }
  };

  const drain = () => {
    try {
      while (queue.length > 0) {
        let out: Output<Subs, View> | undefined;
        // Rule 2: one arrival at a time, with the level-input sampled once.
        while (queue.length > 0) {
          [loop, out] = step(program, loop, queue.shift() as Arrival<M>, level());
          // Rule 3: this call's commands, in order, each once.
          for (const { tag, request } of out.edgeOut) {
            if (interpret === undefined) throw new Error(`no interpreter for ${JSON.stringify(request)}`);
            interpret(request, (outcome) => append({ reply: { tag, value: outcome } }));
          }
        }
        // Rule 4: between calls, once the queue is empty, the latest values go in place.
        subscriptions(out!.subscriptions);
        view(out!.view);
      }
    } catch (error) {
      // Fail-stop (the ledger's FAIL_POLICY): drop the queue, withdraw the level-outputs.
      stopped = true;
      queue.length = 0;
      subscriptions(undefined);
      view(undefined);
      throw error;
    } finally {
      busy = false;
    }
  };

  append(null); // sends `init`'s commands and puts the first level-outputs in place
  return { dispatch: (msg) => append({ dispatch: msg }), refresh: () => append(null) };
}

/** Wraps a reconciler so it is called only on a difference, and remembers what is in place. */
function inPlace<T extends Data>(reconcile: Reconciler<T> | undefined) {
  let placed: T | undefined;
  return (next: T | undefined) => {
    const same = next === undefined || placed === undefined ? next === placed : equal(next, placed);
    if (same) return;
    reconcile?.(next, placed);
    placed = next;
  };
}
