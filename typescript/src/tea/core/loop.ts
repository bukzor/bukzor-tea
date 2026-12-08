/**
 * The loop's `step`, and what it gives: `spec/README.md`, "The loop". The
 * loop's state is the program's. Which messages a program is given is the
 * pump's, its impure caller.
 */

import { AssertionError, isValue, repr } from "./machine.ts";
import type { Machine, Subscription } from "./machine.ts";

/**
 * What one call gave: what it caused, and the subscriptions and view at the
 * state it left. Each subscription is a value: a run keys each machine by its
 * subscription, so one that is no value would not be kept. Its class is the
 * author's, which a type cannot hold to it, so it is asserted here, where
 * every call's are given.
 */
export class Output<Message, View, Caused> {
  readonly caused: readonly Caused[];
  readonly subscriptions: readonly Subscription<Message>[];
  readonly view: View;

  constructor(
    caused: readonly Caused[],
    subscriptions: readonly Subscription<Message>[],
    view: View,
  ) {
    refuseUnlessValues(subscriptions);
    this.caused = caused;
    this.subscriptions = subscriptions;
    this.view = view;
  }
}

/** Assert that each of `subscriptions` is a value (`isValue`). */
export function refuseUnlessValues(subscriptions: Iterable<Subscription<unknown>>): void {
  for (const subscription of subscriptions) {
    if (!isValue(subscription)) {
      throw new AssertionError(
        `${repr(subscription)} is no value: a subscription is compared by its ` +
          "key, as an instance of a class whose fields are values is",
      );
    }
  }
}

/**
 * One call of the loop: a message in, one output out.
 *
 * Deterministic: it reads no clock, performs nothing and draws nothing.
 */
export function step<State, Message, View, Caused>(
  program: Machine<State, Message, View, Caused>,
  state: State,
  message: Message,
): readonly [State, Output<Message, View, Caused>] {
  const [next, caused] = program.update(state, message);
  return [next, new Output(caused, program.subscriptions(next), program.view(next))];
}
