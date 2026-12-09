import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { AssertionError, Each, Running, Sample, Sampled, Show, Started, Time, repr } from "../core/core.ts";
import { Counter, Double, Doubled, Poke, Tick } from "../core/fixtures.ts";
import { Hold } from "../core/core.ts";
import type { Give, Machine, Next, Subscription } from "../core/core.ts";
import { DOUBLER } from "./fixtures.ts";
import { Host, NOBODY, Performer, Read, SyncPerformer } from "./hosting.ts";
import { Failed } from "./pump.ts";
import { Monitor, Updated, monitoring } from "../record/record.ts";
import { World, given, play } from "./testing.ts";

type Seen = readonly unknown[];

type DoublingMessage = Sample<Time, Tick> | Poke | Doubled;

/**
 * At the time at each tick it causes the tick's number to be doubled; once
 * poked, it holds each doubled. Its view is every message it was given.
 */
class DoublesAtTick implements Machine<Seen, DoublingMessage, Seen, Double> {
  init(): Seen {
    return [];
  }

  update(seen: Seen, message: DoublingMessage): Next<Seen, Double> {
    const caused = message instanceof Sample && message.at instanceof Tick ? [new Double(message.at.n)] : [];
    return [[...seen, message], caused];
  }

  subscriptions(seen: Seen): readonly Subscription<DoublingMessage>[] {
    const holds = [new Sampled(Time, Tick), new Each(Poke)];
    return seen.some((m) => m instanceof Poke) ? [...holds, new Each(Doubled)] : holds;
  }

  view(seen: Seen): Seen {
    return seen;
  }
}

type EveryMessage = Started | Poke | Doubled;

/**
 * It holds the start, each poke and each doubled. At a poke it causes one to
 * be doubled. Its view is every message it was given.
 */
class DoublesAtPoke implements Machine<Seen, EveryMessage, Seen, Double> {
  init(): Seen {
    return [];
  }

  update(seen: Seen, message: EveryMessage): Next<Seen, Double> {
    return [[...seen, message], message instanceof Poke ? [new Double(1)] : []];
  }

  subscriptions(_seen: Seen): readonly Each<EveryMessage>[] {
    return [new Each(Started), new Each(Poke), new Each(Doubled)];
  }

  view(seen: Seen): Seen {
    return seen;
  }
}

type TickMessage = Tick | Sample<Time, Tick>;

/**
 * It holds each tick and the time at each tick. At a tick it causes its
 * number to be doubled. A sample it supports only if it `samples`. Its view is
 * how many messages it was given.
 */
class DoublesTicks implements Machine<number, TickMessage, number, Double> {
  readonly samples: boolean;

  constructor(samples: boolean) {
    this.samples = samples;
  }

  init(): number {
    return 0;
  }

  update(count: number, message: TickMessage): Next<number, Double> {
    if (message instanceof Tick) return [count + 1, [new Double(message.n)]];
    if (!this.samples) throw new AssertionError(`${repr(message)} is not supported`);
    return [count + 1, []];
  }

  subscriptions(_count: number): readonly Subscription<TickMessage>[] {
    return [new Each(Tick), new Sampled(Time, Tick)];
  }

  view(count: number): number {
    return count;
  }
}

/** That what is shown be looked at. Its result is a `Looked`. */
class Look {}

/** What was shown, when it was looked at. */
class Looked {
  readonly shown: unknown;

  constructor(shown: unknown) {
    this.shown = shown;
  }
}

/** That the bell be rung. Its source gives `Rang`, if it runs. */
class Ring {}

/** The bell rang. */
class Rang {}

type LookingMessage = Poke | Looked | Rang;

/**
 * At a poke it causes a look and a ring; once poked, it holds the bell. Its
 * view is every message it was given.
 */
class LooksAndRingsAtAPoke implements Machine<Seen, LookingMessage, Seen, Look | Ring> {
  init(): Seen {
    return [];
  }

  update(seen: Seen, message: LookingMessage): Next<Seen, Look | Ring> {
    return [[...seen, message], message instanceof Poke ? [new Look(), new Ring()] : []];
  }

  subscriptions(seen: Seen): readonly Each<LookingMessage>[] {
    const holds = [new Each(Poke), new Each(Looked)];
    return seen.some((m) => m instanceof Poke) ? [...holds, new Each(Rang)] : holds;
  }

  view(seen: Seen): Seen {
    return seen;
  }
}

/** A host module: a screen, which draws each view, and is looked at. */
class Screen {
  shown: Seen = [];

  readonly show = (show: Show<Seen>, _give: Give): void => {
    this.shown = show.view;
  };

  readonly look = (_look: Look, give: Give): void => {
    give(new Looked(this.shown));
  };
}

/** A host module: a screen that fails once, at the first view after its first. */
class FlakyScreen {
  failed = false;

  readonly show = (show: Show<number>, _give: Give): void => {
    if (show.view !== 0 && !this.failed) {
      this.failed = true;
      throw new Error("the screen failed once");
    }
  };
}

/** An event that is no value: its `Map` can change after it is given. */
class Batch {
  readonly items: Map<number, number>;

  constructor(items: Map<number, number>) {
    this.items = items;
  }
}

/** A host module: a bell, which rings only while its source runs. */
class Bell {
  runs = false;

  readonly hold = (hold: Hold, _give: Give): void => {
    this.runs = hold.sources.some((source) => source === Rang);
  };

  readonly ring = (_ring: Ring, give: Give): void => {
    if (this.runs) give(new Rang());
  };
}

/** Each message the monitor named `name` was given, while `body` ran. */
function messages(name: string, body: () => void): unknown[] {
  const given: unknown[] = [];
  monitoring(
    [name],
    (record) => {
      if (record instanceof Updated) given.push(record.message);
    },
    body,
  );
  return given;
}

describe("Pump", () => {
  it("holds and shows as a call does before it performs what it caused", () => {
    const [world, screen, bell] = [new World<Seen>(), new Screen(), new Bell()];
    const host = new Host(
      new Running(new LooksAndRingsAtAPoke()),
      new Performer(Look, screen.look).plus(new Performer(Ring, bell.ring)),
      world.performer.plus(new Performer(Show<Seen>, screen.show)).plus(new Performer(Hold, bell.hold)),
    );

    host.give(new Poke());

    // The look sees what the poke's call shows; the ring, the bell it holds.
    assert.deepEqual(world.shown.at(-1), [new Poke(), new Looked([new Poke()]), new Rang()]);
  });

  it("refuses an event that is not a value as it is appended", () => {
    const world = new World<number>();
    const host = new Host(new Running(new Counter(1)), NOBODY, world.performer);

    assert.throws(() => host.give(new Tick(1), new Batch(new Map())), {
      name: "AssertionError",
      message: /^Batch\(items=Map\(\)\) is no value/,
    });
    host.give(new Tick(2));

    // Nothing of the refused give was appended.
    assert.deepEqual(world.shown, [0, 1]);
  });

  it("takes nothing once a drain has thrown, and says so", () => {
    const world = new World<number>();
    const screen = new Performer(Show<number>, new FlakyScreen().show);
    const host = new Host(new Running(new Counter(1)), NOBODY, world.performer.plus(screen));

    const first = catching(() => host.give(new Tick(1)));
    const later = catching(() => host.give(new Tick(2)));

    assert.match(String(first), /the screen failed once/);
    assert.ok(later instanceof Failed);
    assert.equal(later.cause, first);
    assert.deepEqual(world.shown, [0, 1]);
  });

  it("has its host read and queue nothing once it has failed", () => {
    const world = new World<number>();
    const reads: Read[] = [];
    const reader = new SyncPerformer(Read, (read: Read) => {
      reads.push(read);
      return [];
    });
    const screen = new Performer(Show<number>, new FlakyScreen().show);
    const host = new Host(new Running(new Counter(1)), NOBODY, world.performer.plus(screen).plus(reader));
    assert.throws(() => host.give(new Tick(1)), /the screen failed once/);
    reads.length = 0;

    assert.throws(() => host.give(new Tick(2), new Tick(3)), Failed);

    assert.deepEqual([reads, host.pump.queue], [[], []]);
  });

  it("fails at a whole event: the program threw, so nothing its event caused is performed", () => {
    assert.deepEqual(failingAtATick(false, "AssertionError"), [[new Tick(1)], []]);
  });

  it("fails at a whole event: a performer threw, and the program was given all of its event", () => {
    assert.deepEqual(failingAtATick(true, "Error"), [
      [new Tick(1), new Sample(new Time(0), new Tick(1))],
      [new Double(1)],
    ]);
  });

  it("gives the program a result given before it is held, at its turn", () => {
    assert.deepEqual(given(new DoublesAtTick(), [[100, [new Tick(1), new Poke()]]]), [
      new Sample(new Time(100), new Tick(1)),
      new Poke(),
      new Doubled(1, 2),
    ]);
  });

  it("is given a reading just before every event: the start, an event, a result", () => {
    const taken = messages("run", () => {
      play(new Monitor("run", new Running(new DoublesAtPoke())), [[100, [new Poke()]]], DOUBLER);
    });

    assert.deepEqual(taken, [
      new Time(0),
      new Started(),
      new Time(100),
      new Poke(),
      new Time(100),
      new Doubled(1, 2),
    ]);
  });
});

/** What `body` throws. */
function catching(body: () => void): unknown {
  try {
    body();
  } catch (error) {
    return error;
  }
  throw new Error("it threw nothing");
}

/**
 * What a monitor of `DoublesTicks(samples)` was given, and what its doubler
 * was handed, on a host given a tick, as it throws `error`'s kind: the doubler
 * throws.
 */
function failingAtATick(samples: boolean, error: string): readonly [unknown[], Double[]] {
  const doubled: Double[] = [];
  const double = (caused: Double, _give: Give): void => {
    doubled.push(caused);
    throw new Error("the doubler failed");
  };

  const taken = messages("p", () => {
    const program = new Monitor("p", new DoublesTicks(samples));
    const host = new Host(new Running(program), new Performer(Double, double), new World<number>().performer);
    assert.throws(() => host.give(new Tick(1)), { name: error });
  });
  return [taken, doubled];
}
