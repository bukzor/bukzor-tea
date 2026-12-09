import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Each, Hold, InPlace, MachinePair, MachineParallel, Placed, Running, Sample, Sampled, Started, Time, repr } from "../core/core.ts";
import { Counter, Double, Doubled, FirstDoubled, Poke, Position, Witness } from "../core/fixtures.ts";
import type { Give, Machine, Next, Subscription } from "../core/core.ts";
import { DOUBLER, doubles } from "./fixtures.ts";
import { Host, NOBODY, Performer, Read, SyncPerformer } from "./hosting.ts";
import { World, run } from "./testing.ts";

/** That `n` be doubled, asked twice. */
class DoubleTwice extends Double {}

type Seen = readonly unknown[];

/**
 * At the start it causes each of `causes`, and it holds each doubled. Its view
 * is every doubled it was given.
 */
class CausesAtTheStart<Cause> implements Machine<Seen, Started | Doubled, Seen, Cause> {
  readonly causes: readonly Cause[];

  constructor(causes: readonly Cause[]) {
    this.causes = causes;
  }

  init(): Seen {
    return [];
  }

  update(seen: Seen, message: Started | Doubled): Next<Seen, Cause> {
    return message instanceof Doubled ? [[...seen, message], []] : [seen, this.causes];
  }

  subscriptions(_seen: Seen): readonly Each<Started | Doubled>[] {
    return [new Each(Started), new Each(Doubled)];
  }

  view(seen: Seen): Seen {
    return seen;
  }
}

/**
 * It holds each poke and `first`, and from its first poke on `then` too. Its
 * view is every message it was given.
 */
class HoldsMorePoked implements Machine<Seen, unknown, Seen> {
  readonly first: readonly Subscription<unknown>[];
  readonly then: readonly Subscription<unknown>[];

  constructor(first: readonly Subscription<unknown>[], then: readonly Subscription<unknown>[] = []) {
    this.first = first;
    this.then = then;
  }

  init(): Seen {
    return [];
  }

  update(seen: Seen, message: unknown): Next<Seen> {
    return [[...seen, message], []];
  }

  subscriptions(seen: Seen): readonly Subscription<unknown>[] {
    const then = seen.some((m) => m instanceof Poke) ? this.then : [];
    return [new Each(Poke), ...this.first, ...then];
  }

  view(seen: Seen): Seen {
    return seen;
  }
}

describe("Performer", () => {
  it("places what a module gives by the give it gives through", () => {
    const gives: Give[] = [];
    const doubleThroughTheFirstGive = (caused: Double, give: Give): void => {
      gives.push(give);
      doubles(caused, gives[0] ?? give);
    };

    const program = new MachinePair(
      new CausesAtTheStart([new Double(5)]),
      new CausesAtTheStart([new Double(7)]),
    );
    const world = run(program, [], new Performer(Double, doubleThroughTheFirstGive));

    // Each doubled is given in the first cause's place.
    assert.deepEqual(world.shown.at(-1), [
      new Placed(0, [new Doubled(5, 10), new Doubled(7, 14)]),
      new Placed(1, []),
    ]);
  });

  it("refuses to be a plain performer of Read, which is asked", () => {
    assert.throws(() => new Performer(Read, () => {}), {
      name: "AssertionError",
      message: /new SyncPerformer\(Read/,
    });
  });
});

describe("Host", () => {
  it("fails naming a cause no module performs", () => {
    // The checker passes it: a `Class<Double>` admits a class below it.
    const twiceOnly = new Performer<Double>(DoubleTwice, doubles);

    assert.throws(
      () =>
        new Host(new Running(new CausesAtTheStart([new Double(4)])), twiceOnly, new World<Seen>().performer),
      { name: "AssertionError", message: /^no module performs Double\(n=4\)/ },
    );
  });

  it("hands the world only what the pump causes", () => {
    const [world, mine] = [new World<Seen>(), new Array<Hold>()];

    new Host(
      new Running(new CausesAtTheStart([new Hold([])])),
      new Performer(Hold, (hold) => mine.push(hold)),
      world.performer,
    );

    assert.deepEqual(mine, [new Hold([])]);
    assert.deepEqual(world.held, [[Started, Doubled]]);
  });

  it("refuses a reading in a place", () => {
    const placed = new SyncPerformer(Read, () => [new Placed(0, new Position(3))]);

    assert.throws(
      () => new Host(new Running(new Counter(1)), NOBODY, new World<number>().performer.plus(placed)),
      { name: "AssertionError", message: /^a reading in a place, among \[Time\(now=0\), Placed\(/ },
    );
  });
});

/**
 * A host that reads a dense source just before every event leaves out the rest
 * of its events. It refuses a subscription that could tell.
 */
describe("what a host cannot serve", () => {
  it("refuses each of a dense source as it is held, naming both", () => {
    assert.throws(
      () => new Host(new Running(new HoldsMorePoked([new Each(Time)])), NOBODY, new World<Seen>().performer),
      { name: "AssertionError", message: /^Each\(source=Time\) is refused: .* `Time`/ },
    );
  });

  it("refuses one taken up where the sources held stay the same", () => {
    const program = new HoldsMorePoked([new Sampled(Time, Poke)], [new Each(Time)]);
    const host = new Host(new Running(program), NOBODY, new World<Seen>().performer);

    assert.throws(() => host.give(new Poke()), { message: /^Each\(source=Time\) is refused/ });
  });

  it("refuses one in a place", () => {
    const program = new MachinePair(new HoldsMorePoked([new Each(Time)]), new Counter(1));
    const held = repr(new InPlace(0, new Each(Time)));

    assert.throws(() => run(program, [], NOBODY), (error: Error) => error.message.startsWith(held));
  });

  it("refuses each of Object, which is given every event", () => {
    assert.throws(
      () => new Host(new Running(new HoldsMorePoked([new Each(Object)])), NOBODY, new World<Seen>().performer),
      { message: /^Each\(source=Object\) is refused/ },
    );
  });

  it("serves what samples it in a place", () => {
    const program = new MachinePair(new HoldsMorePoked([new Sampled(Time, Poke)]), new Counter(1));

    const world = run(program, [[5, [new Placed(0, new Poke())]]], NOBODY);

    assert.deepEqual(world.shown.at(-1), [
      new Placed(0, [new Poke(), new Sample(new Time(5), new Poke())]),
      new Placed(1, 0),
    ]);
  });
});

/** An event whose class has a field not `readonly`. */
class Clicked {
  at = 0;
}

/**
 * What the checker refuses: a host none of whose program's modules performs a
 * class of cause its program causes, in any place, or none of whose world's
 * modules performs `Show`; and so a program that causes `Hold` with no module
 * of its own of it, and a row of two or three whose part causes what no module
 * performs; so too where the performer is made inline, of a module that takes
 * whatever it is handed. And what is no event, `null`. `pnpm check` holds each
 * line to its refusal; it never runs.
 *
 * Python's checker refuses two more that this one passes: an event whose
 * class has a field that is not `readonly` (`Clicked`), and a class given for
 * its instance (`Poke`). Each is an object, as an event is; the pump refuses
 * the class as it is appended, and nothing refuses `Clicked`.
 */
export function refusedByTheChecker(): void {
  const holds = (_hold: Hold, _give: Give): void => {};
  const ignores = (_caused: unknown, _give: Give): void => {};
  const nothing = (_caused: unknown): readonly [] => [];
  const world = new World<Seen>().performer;
  const doubling = new Running(new CausesAtTheStart([new Double(4)]));
  const quiet = new Running(new CausesAtTheStart<never>([]));
  const three = new MachineParallel(new Counter(1), new FirstDoubled([1]), new Witness());

  // @ts-expect-error: a cause nobody performs
  run(new CausesAtTheStart([new Double(4)]), [], NOBODY);
  // @ts-expect-error: a cause nobody performs, on a host
  new Host(doubling, NOBODY, world);
  // @ts-expect-error: a world that does not show
  new Host(quiet, DOUBLER, new Performer(Hold, holds));
  // @ts-expect-error: a world of a reader that does not show
  new Host(quiet, DOUBLER, new Performer(Hold, holds).plus(new SyncPerformer(Read, nothing)));
  // @ts-expect-error: a performer of another class, made inline of a module that takes anything
  new Host(doubling, new Performer(Doubled, ignores), world);
  // @ts-expect-error: a world of a module that takes anything, of `Hold` alone
  new Host(quiet, NOBODY, new Performer(Hold, ignores));
  // @ts-expect-error: a sync performer of another class
  new Host(doubling, new SyncPerformer(Doubled, nothing), world);
  // @ts-expect-error: a program that causes `Hold`, with no module of its own of it
  run(new CausesAtTheStart([new Hold([])]), [], NOBODY);
  // @ts-expect-error: a part's cause nobody performs, in a row of two
  run(new MachinePair(new Counter(1), new CausesAtTheStart([new Double(4)])), [], NOBODY);
  // @ts-expect-error: a part's cause nobody performs, in a row of three
  run(three, [], NOBODY);
  // @ts-expect-error: no event
  run(new CausesAtTheStart<never>([]), [[0, [null]]], NOBODY);

  run(new CausesAtTheStart<never>([]), [[0, [new Clicked(), Poke]]], NOBODY);
}
