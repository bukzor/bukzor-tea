/**
 * A parent of a row: a tea machine made of a row of parts, subscriptions of
 * its own and two functions of its author's, written with the core's public
 * interface alone. It adds no law: it is defined from its row.
 */

import { AssertionError, Placed, repr } from "../core/core.ts";
import type { Machine, Next, Subscription } from "../core/core.ts";

/** What a parent is made of, besides its row: its own subscriptions, and two functions. */
export interface Of<Own, PartMessage, Views, View> {
  /** The subscriptions of its own it holds, always, before its parts'. */
  readonly holds: readonly Subscription<Own>[];
  /** The placed messages its parts are handed of one of its own, in order. */
  readonly handed: (own: Own) => readonly PartMessage[];
  /** What it shows of its parts' views. */
  readonly shows: (views: Views) => View;
}

/**
 * `parts`, behind messages of its own. It `holds` subscriptions of its own,
 * then what its parts hold. Of each of its own messages, its parts are
 * `handed` the placed messages `handed` gives, in order, and it causes what
 * they cause; a placed message, what its parts' subscriptions give, its parts
 * are handed as it is. It `shows` a function of its parts' views. Its state is
 * theirs. Each type is said by the arguments it is made of.
 *
 * Tentative: it has one user, the canvas, and a second parent that it serves,
 * or fails to, settles it.
 *
 * Its own messages are in no place, and nothing checks it: a placed one is
 * handed to the parts, never to `handed`. The run gives `update` a message
 * alone, so only a place tells the two apart, and no type says "not placed".
 *
 * What it holds of its own is fixed, and neither function is given the parts'
 * state: so it reads of its parts only what their four functions give, and
 * parents of rows that no messages tell apart are not told apart (found by the
 * kernel session, of a `holds` that was given the state).
 */
export class Parent<State, Own, PartMessage extends Placed<number, unknown>, Views, View, Caused>
  implements Machine<State, Own | PartMessage, View, Caused>
{
  readonly parts: Machine<State, PartMessage, Views, Caused>;
  readonly holds: readonly Subscription<Own>[];
  readonly handed: (own: Own) => readonly PartMessage[];
  readonly shows: (views: Views) => View;

  constructor(
    parts: Machine<State, PartMessage, Views, Caused>,
    { holds, handed, shows }: Of<Own, NoInfer<PartMessage>, NoInfer<Views>, View>,
  ) {
    this.parts = parts;
    this.holds = holds;
    this.handed = handed;
    this.shows = shows;
  }

  init(): State {
    return this.parts.init();
  }

  update(state: State, message: Own | PartMessage): Next<State, Caused> {
    if (this.#isItsParts(message)) return this.parts.update(state, message);
    if (!this.#isItsOwn(message)) throw new AssertionError(repr(message));
    const caused: Caused[] = [];
    for (const handed of this.handed(message)) {
      const [next, more] = this.parts.update(state, handed);
      state = next;
      caused.push(...more);
    }
    return [state, caused];
  }

  #isItsParts(message: Own | PartMessage): message is PartMessage {
    return message instanceof Placed;
  }

  #isItsOwn(message: Own | PartMessage): message is Own {
    return !(message instanceof Placed);
  }

  subscriptions(state: State): readonly Subscription<Own | PartMessage>[] {
    return [...this.holds, ...this.parts.subscriptions(state)];
  }

  view(state: State): View {
    return this.shows(this.parts.view(state));
  }
}
