/**
 * The pump: the impure caller of a run, as `spec/README.md`, "The pump", states
 * it. Its numbered comments are that section's rules, by their numbers.
 */

import { AssertionError, Changes, Output, isValue, repr } from "../core/core.ts";
import type { Event, Hold, Machine, Run, Show, Subscription } from "../core/core.ts";

/**
 * The pump has failed, and takes nothing more: a drain threw this error's
 * `cause`.
 */
export class Failed extends Error {
  override name = "Failed";
}

/**
 * A program's run, as a tea machine (`Running`, or a monitor of it), and the
 * state it has reached; a first-in-first-out queue of events; the outputs the
 * run gave whose changes and causes are not yet performed; `Changes`, which
 * gives those changes; and three functions of its host's: what refuses a
 * subscription the host cannot serve, what performs what the program causes,
 * and what performs `Hold` and `Show`.
 *
 * A pump wires no source of events itself: a `Hold` starts and stops the
 * sources the program's subscriptions name, and its host appends what they
 * give, then calls `drain`.
 *
 * Made, it begins the run, and holds the output of its first state, what the
 * run holds and shows there, not yet performed. Its first drain causes `Hold`
 * and `Show` of that state before it takes any event: so its host knows what
 * the program holds before the program is given anything.
 */
export class Pump<State, Message, View, Caused> {
  readonly running: Machine<Run<State, Message, View, Caused>, unknown, View, Output<Message, View, Caused>>;
  readonly perform: (caused: Caused) => void;
  readonly change: (change: Hold | Show<View>) => void;
  readonly refuseUnserved: (subscriptions: readonly Subscription<unknown>[]) => void;
  readonly queue: Event[] = [];
  draining = false;
  /** What the drain that failed it threw, once one has. */
  failure: { readonly error: unknown } | null = null;
  run: Run<State, Message, View, Caused>;
  readonly unperformed: Output<unknown, View, Caused>[];
  changes = new Changes<View>();

  constructor(
    running: Machine<Run<State, Message, View, Caused>, unknown, View, Output<Message, View, Caused>>,
    perform: (caused: Caused) => void,
    change: (change: Hold | Show<View>) => void,
    refuseUnserved: (subscriptions: readonly Subscription<unknown>[]) => void,
  ) {
    this.running = running;
    this.perform = perform;
    this.change = change;
    this.refuseUnserved = refuseUnserved;
    this.run = running.init();
    this.unperformed = [
      new Output<unknown, View, Caused>([], running.subscriptions(this.run), running.view(this.run)),
    ];
  }

  /**
   * 1. Whatever happens is appended to the queue, each event a value
   * (`isValue`): all of `events`, in order, or none. This never steps the run.
   *
   * The checker refuses a primitive and `null`; it passes a class given for its
   * instance, and an instance that holds what is no value, as a `Map`. The
   * assertion is for those.
   */
  append(...events: readonly Event[]): void {
    for (const event of events) {
      if (!isValue(event)) {
        throw new AssertionError(
          `${repr(event)} is no value: an event is counted once by its key, ` +
            "and recorded, so it is an instance of a class whose fields are values",
        );
      }
    }
    this.queue.push(...events);
  }

  /**
   * Perform each output not yet performed, then take everything in the queue,
   * in order, until it is empty. Asked while it drains, it does nothing more:
   * the drain under way takes what was appended.
   *
   * A drain that throws fails the pump, and does nothing else: the error is
   * thrown, and every later drain throws `Failed`, whose cause it is, taking
   * nothing. The run stays where its last step that returned left it, at a
   * whole event.
   */
  drain(): void {
    this.refuseIfFailed();
    if (this.draining) return;
    this.draining = true;
    try {
      this.performUnperformed();
      for (let event = this.queue.shift(); event !== undefined; event = this.queue.shift()) {
        this.take(event);
      }
    } catch (error) {
      this.failure = { error };
      throw error;
    }
    this.draining = false;
  }

  /**
   * Once a drain has thrown, throw `Failed`, whose cause is what it threw: a
   * failed pump takes nothing more, and says so.
   */
  refuseIfFailed(): void {
    if (this.failure !== null) {
      throw new Failed("the pump failed at an earlier drain", { cause: this.failure.error });
    }
  }

  /**
   * Step the run at `event` (rules 2 and 5, in `tea/core/run.ts`), and perform
   * the output of each call it made.
   */
  take(event: Event): void {
    const [run, outputs] = this.running.update(this.run, event);
    this.run = run;
    this.unperformed.push(...outputs);
    this.performUnperformed();
  }

  /** Perform each output not yet performed, in order. */
  performUnperformed(): void {
    for (let output = this.unperformed.shift(); output !== undefined; output = this.unperformed.shift()) {
      // 3. Refuse what the host cannot serve, as it is held. Then cause `Hold`
      // or `Show` of what changed: before what the call caused is performed,
      // so that a cause acts on the world the call's output describes.
      this.refuseUnserved(output.subscriptions);
      const [changes, changed] = this.changes.step(output);
      this.changes = changes;
      for (const change of changed) this.change(change);

      // 4. Perform what the call caused, in order, each once.
      for (const caused of output.caused) this.perform(caused);
    }
  }
}
