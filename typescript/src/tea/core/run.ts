/**
 * A run: a program with the mealy machine of each subscription it holds, as one
 * mealy machine over events, whose step is the program's turn at an event:
 * `spec/README.md`, "The pump", rules 2 and 5. Its numbered comments are those
 * rules. Pure: the queue, performing and failing are the pump's.
 */

import { Output, refuseUnlessValues, step } from "./loop.ts";
import { AssertionError, isValue, key, repr } from "./machine.ts";
import type { Machine, Mealy, Subscription } from "./machine.ts";

/**
 * `program`, at `state`, and the mealy machine of each subscription it holds
 * there, each at the state it has reached, by the subscription's `key`. At
 * each event it gives the output of each call of `step` it makes, in order.
 */
export class Run<State, Message, View, Caused> implements Mealy<Output<Message, View, Caused>> {
  readonly program: Machine<State, Message, View, Caused>;
  readonly state: State;
  readonly machines: ReadonlyMap<string, readonly [Subscription<Message>, Mealy<Message>]>;

  constructor(
    program: Machine<State, Message, View, Caused>,
    state: State,
    machines: ReadonlyMap<string, readonly [Subscription<Message>, Mealy<Message>]>,
  ) {
    this.program = program;
    this.state = state;
    this.machines = machines;
  }

  step(
    event: unknown,
  ): readonly [Run<State, Message, View, Caused>, readonly Output<Message, View, Caused>[]] {
    // 2. Step the machine of each subscription held. Give the program what
    // they give, each once, in order: each only while a subscription that
    // gave it is still held.
    const kept = new Map<string, Mealy<Message>>();
    const givenBy = new Map<string, readonly [Message, Set<string>]>();
    for (const [heldKey, [subscription, machine]] of this.machines) {
      const [next, messages] = machine.step(event);
      kept.set(heldKey, next);
      for (const message of messages) {
        if (!isValue(message)) {
          throw new AssertionError(
            `${repr(subscription)} gave ${repr(message)}, which is no value: a ` +
              "message is counted once by its key, as an instance of a class " +
              "whose fields are values is",
          );
        }
        const given = givenBy.get(key(message)) ?? [message, new Set<string>()];
        given[1].add(heldKey);
        givenBy.set(key(message), given);
      }
    }
    let state = this.state;
    let held: readonly Subscription<Message>[] = [...this.machines.values()].map(([s]) => s);
    let holding = new Set(this.machines.keys());
    const outputs: Output<Message, View, Caused>[] = [];
    for (const [message, givers] of givenBy.values()) {
      if (![...givers].some((giver) => holding.has(giver))) {
        continue; // dropped: each subscription that gave it was dropped
      }
      const [next, output] = step(this.program, state, message);
      state = next;
      outputs.push(output);
      held = output.subscriptions;
      holding = new Set(held.map(key));
      for (const k of kept.keys()) if (!holding.has(k)) kept.delete(k);
    }

    // 5. Keep the machine of each subscription held at every call; start the
    // machine of each other held at its first state.
    const machines = new Map(
      held.map((s): readonly [string, readonly [Subscription<Message>, Mealy<Message>]] => [
        key(s),
        [s, kept.get(key(s)) ?? s],
      ]),
    );
    return [new Run(this.program, state, machines), outputs];
  }
}

/**
 * `program` run from its first state, each subscription it holds at its
 * machine's first state; and the output of that state, which caused nothing.
 */
export function begin<State, Message, View, Caused>(
  program: Machine<State, Message, View, Caused>,
): readonly [Run<State, Message, View, Caused>, Output<Message, View, Caused>] {
  const running = new Running(program);
  const run = running.init();
  return [run, new Output<Message, View, Caused>([], running.subscriptions(run), running.view(run))];
}

/**
 * `program`'s run, as a tea machine: so a pump steps it as any machine, and a
 * monitor wraps it as any machine. It begins at the program's first state,
 * each subscription held there at its machine's first state. At each event it
 * is given, it gives the output of each call of `step` it made. It holds and
 * shows what the program holds and shows at the state its run has reached.
 */
export class Running<State, Message, View, Caused>
  implements
    Machine<Run<State, Message, View, Caused>, unknown, View, Output<Message, View, Caused>>
{
  readonly program: Machine<State, Message, View, Caused>;

  constructor(program: Machine<State, Message, View, Caused>) {
    this.program = program;
  }

  init(): Run<State, Message, View, Caused> {
    const state = this.program.init();
    const held = this.program.subscriptions(state);
    refuseUnlessValues(held);
    return new Run(this.program, state, new Map(held.map((s) => [key(s), [s, s]])));
  }

  update(
    run: Run<State, Message, View, Caused>,
    event: unknown,
  ): readonly [Run<State, Message, View, Caused>, readonly Output<Message, View, Caused>[]] {
    return run.step(event);
  }

  subscriptions(run: Run<State, Message, View, Caused>): readonly Subscription<Message>[] {
    return this.program.subscriptions(run.state);
  }

  view(run: Run<State, Message, View, Caused>): View {
    return this.program.view(run.state);
  }
}
