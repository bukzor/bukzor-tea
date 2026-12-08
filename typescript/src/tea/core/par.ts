/**
 * A row of tea machines side by side, as one: `MachineParallel`; and the row of
 * two, `MachinePair`. A part is told apart by its place, its index in the row,
 * and has no name. What it is given, causes, shows and holds is placed;
 * whoever performs a placed cause or shows a placed view gives what follows it
 * in the same place (`Placed.within`), so each part is given what its own
 * subscriptions give.
 */

import { AssertionError, Placed, repr } from "./machine.ts";
import type { Machine, Mealy, Next, Source, Subscription } from "./machine.ts";

/** A `Cause`, in no place or in places at any depth. */
export type Anywhere<Cause> = Cause | Placed<number, Anywhere<Cause>>;

/**
 * What `subscription` gives, at `place`. Its machine steps the subscription's
 * at each event at `place`, as the value it places, and at each event in no
 * place.
 */
export class InPlace<Message, Index extends number>
  implements Subscription<Placed<Index, Message>>
{
  readonly place: Index;
  readonly subscription: Subscription<Message>;

  constructor(place: Index, subscription: Subscription<Message>) {
    this.place = place;
    this.subscription = subscription;
  }

  get sources(): readonly Source[] {
    return this.subscription.sources;
  }

  get samples(): readonly Source[] {
    return this.subscription.samples ?? [];
  }

  step(event: unknown): readonly [Mealy<Placed<Index, Message>>, readonly Placed<Index, Message>[]] {
    return new Placing(this.place, this.subscription).step(event);
  }
}

/** The mealy machine of an `InPlace`: `machine`, the state its subscription's has reached. */
class Placing<Message, Index extends number> implements Mealy<Placed<Index, Message>> {
  readonly place: Index;
  readonly machine: Mealy<Message>;

  constructor(place: Index, machine: Mealy<Message>) {
    this.place = place;
    this.machine = machine;
  }

  step(event: unknown): readonly [Placing<Message, Index>, readonly Placed<Index, Message>[]] {
    if (event instanceof Placed) {
      if (event.place !== this.place) return [this, []];
      event = event.value;
    }
    const [machine, messages] = this.machine.step(event);
    return [new Placing(this.place, machine), messages.map((m) => new Placed(this.place, m))];
  }
}

/** A tea machine as its row holds it, its types unsaid: the row's own type says them. */
export type Part = Machine<unknown, unknown, unknown, unknown>;

/** What a part's four types are. */
type Of<P> =
  P extends Machine<infer State, infer Message, infer View, infer Caused>
    ? { state: State; message: Message; view: View; caused: Caused }
    : never;

/** The index a row's key names: exactly, of a tuple; any `number`, of an array. */
type IndexOf<Key> = Key extends `${infer N extends number}` ? N : number;

/** A row's state: each part's, at its index. */
export type States<Parts extends readonly Part[]> = {
  readonly [I in keyof Parts]: Of<Parts[I]>["state"];
};

/** A row's message: a part's, at its index. */
export type Messages<Parts extends readonly Part[]> = {
  [I in keyof Parts]: Placed<IndexOf<I>, Of<Parts[I]>["message"]>;
}[number];

/** A row's view: each part's, at its index. */
export type Views<Parts extends readonly Part[]> = {
  readonly [I in keyof Parts]: Placed<IndexOf<I>, Of<Parts[I]>["view"]>;
};

/** What a row causes: what a part causes, at its index. */
export type Causes<Parts extends readonly Part[]> = {
  [I in keyof Parts]: Placed<IndexOf<I>, Of<Parts[I]>["caused"]>;
}[number];

/**
 * `parts`, side by side. Its state is theirs, in a row; it shows what each
 * shows, holds what each holds, and causes what each causes, each at that
 * part's place; and it hands each part what is at its place.
 *
 * Its type is said by its parts' tuple, of any length: each place by its
 * index, each of its own part's type; of an array of parts of one type, each
 * place a `number`. What that type lets through, the run asserts: a place is
 * an index of a part, and a state has one for each part. The checker does not
 * hold the signatures of the four functions to their bodies, which overloads
 * keep apart; `par.test.ts` holds the body to the same places.
 */
export class MachineParallel<Parts extends readonly Part[]>
  implements Machine<States<Parts>, Messages<Parts>, Views<Parts>, Causes<Parts>>
{
  readonly parts: Parts;

  constructor(...parts: Parts) {
    this.parts = parts;
  }

  #assertOneStatePerPart(state: readonly unknown[]): void {
    if (state.length !== this.parts.length) {
      throw new AssertionError(
        `${repr(state)} is no state of a row of ${this.parts.length}: it holds ` +
          "one state for each part",
      );
    }
  }

  init(): States<Parts>;
  init(): readonly unknown[] {
    return this.parts.map((part) => part.init());
  }

  update(state: States<Parts>, message: Messages<Parts>): Next<States<Parts>, Causes<Parts>>;
  update(
    state: readonly unknown[],
    message: Placed<number, unknown>,
  ): Next<readonly unknown[], Placed<number, unknown>> {
    this.#assertOneStatePerPart(state);
    const i = message.place;
    const part = this.parts[i];
    if (part === undefined) {
      throw new AssertionError(
        `${repr(message)} is at no place of a row of ${this.parts.length}`,
      );
    }
    const [s, caused] = part.update(state[i], message.value);
    return [
      [...state.slice(0, i), s, ...state.slice(i + 1)],
      caused.map((c) => new Placed(i, c)),
    ];
  }

  view(state: States<Parts>): Views<Parts>;
  view(state: readonly unknown[]): readonly Placed<number, unknown>[] {
    this.#assertOneStatePerPart(state);
    return this.parts.map((part, i) => new Placed(i, part.view(state[i])));
  }

  subscriptions(state: States<Parts>): readonly Subscription<Messages<Parts>>[];
  subscriptions(state: readonly unknown[]): readonly Subscription<Placed<number, unknown>>[] {
    this.#assertOneStatePerPart(state);
    return this.parts.flatMap((part, i) =>
      part.subscriptions(state[i]).map((subscription) => new InPlace(i, subscription)),
    );
  }
}

/** `first` and `second`, side by side: the row of two. */
export class MachinePair<First extends Part, Second extends Part> extends MachineParallel<
  [First, Second]
> {
  constructor(first: First, second: Second) {
    super(first, second);
  }
}
