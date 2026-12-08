import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Time } from "./clock.ts";
import { Poke, Tick, Tock, Twice } from "./fixtures.ts";
import type { Machine, Mealy, Next, Source, Subscription } from "./machine.ts";
import { begin } from "./run.ts";
import { Sample } from "./sampling.ts";

/** A subscription of its own that holds a `Map`, which is no value. It gives nothing. */
class HeldByMap implements Subscription<Tick> {
  readonly ticks = new Map<number, Tick>();

  get sources(): readonly Source[] {
    return [Tick];
  }

  step(_event: unknown): readonly [Mealy<Tick>, readonly Tick[]] {
    return [this, []];
  }
}

/** Each tick, in a plain object, which is no value. */
class Boxed implements Subscription<{ tick: Tick }> {
  get sources(): readonly Source[] {
    return [Tick];
  }

  step(event: unknown): readonly [Boxed, readonly { tick: Tick }[]] {
    return [this, event instanceof Tick ? [{ tick: event }] : []];
  }
}

/** It holds `subscription`, and nothing else. */
class Holds<Message> implements Machine<null, Message, null> {
  readonly subscription: Subscription<Message>;

  constructor(subscription: Subscription<Message>) {
    this.subscription = subscription;
  }

  init(): null {
    return null;
  }

  update(_state: null, _message: Message): Next<null> {
    return [null, []];
  }

  subscriptions(_state: null): readonly Subscription<Message>[] {
    return [this.subscription];
  }

  view(_state: null): null {
    return null;
  }
}

/** A flag, which may carry a boolean or any number. */
class Flag {
  readonly value: boolean | number;

  constructor(value: boolean | number) {
    this.value = value;
  }
}

/** At each poke it gives `flags`, in order. */
class Gives implements Subscription<Flag> {
  readonly flags: readonly Flag[];

  constructor(flags: readonly Flag[]) {
    this.flags = flags;
  }

  get sources(): readonly Source[] {
    return [Poke];
  }

  step(event: unknown): readonly [Gives, readonly Flag[]] {
    return [this, event instanceof Poke ? this.flags : []];
  }
}

/** It holds `subscription`, and shows each message it was given. */
class Gathers<Message> implements Machine<readonly Message[], Message, readonly Message[]> {
  readonly subscription: Subscription<Message>;

  constructor(subscription: Subscription<Message>) {
    this.subscription = subscription;
  }

  init(): readonly Message[] {
    return [];
  }

  update(state: readonly Message[], message: Message): Next<readonly Message[]> {
    return [[...state, message], []];
  }

  subscriptions(_state: readonly Message[]): readonly Subscription<Message>[] {
    return [this.subscription];
  }

  view(state: readonly Message[]): readonly Message[] {
    return state;
  }
}

describe("Run", () => {
  it("gives a message once, though equal subscriptions made apart give it", () => {
    const events = [
      ...[new Time(100), new Tick(7), new Poke(), new Tick(8)],
      ...[new Time(200), new Poke(), new Tick(9), new Poke(), new Tock(10)],
    ];
    let [run] = begin(new Twice());
    for (const event of events) [run] = run.step(event);

    assert.deepEqual(run.program.view(run.state), [
      ...[new Sample(new Time(100), new Tick(7)), new Poke()],
      ...[new Sample(new Time(100), new Tick(8)), new Poke()],
      ...[new Sample(new Time(200), new Tick(9)), new Poke()],
      new Sample(new Time(200), new Tock(10)),
    ]);
  });

  it("gives each message once, telling classes apart", () => {
    const cases: [readonly (boolean | number)[], readonly (boolean | number)[]][] = [
      [[true, 1], [true, 1]],
      [[Number.NaN, Number.NaN], [Number.NaN]],
    ];
    for (const [flags, messages] of cases) {
      let [run] = begin(new Gathers(new Gives(flags.map((f) => new Flag(f)))));
      [run] = run.step(new Poke());
      assert.deepEqual(run.program.view(run.state), messages.map((m) => new Flag(m)));
    }
  });

  it("refuses a subscription that is no value", () => {
    assert.throws(() => begin(new Holds(new HeldByMap())), {
      name: "AssertionError",
      message: /is no value/,
    });
  });

  it("refuses a message that is no value, naming its subscription", () => {
    const [run] = begin(new Holds(new Boxed()));

    assert.throws(() => run.step(new Tick(1)), {
      name: "AssertionError",
      message: /^Boxed\(\) gave/,
    });
  });
});
