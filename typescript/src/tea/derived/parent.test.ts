import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Each, InPlace, MachinePair, Placed, Started } from "../core/core.ts";
import { Counter, Double, Doubled, FirstDoubled, Poke, Tick } from "../core/fixtures.ts";
import type { Doubling } from "../core/fixtures.ts";
import { Parent } from "./parent.ts";

/**
 * A counter and a doubler, behind a poke: at a poke it ticks the counter twice
 * and starts the doubler. It shows the sum of what they show.
 */
const POKED = new Parent(new MachinePair(new Counter(1), new FirstDoubled([5])), {
  holds: [new Each(Poke)],
  handed: () => [new Placed(0, new Tick(1)), new Placed(1, new Started()), new Placed(0, new Tick(2))],
  shows: ([counted, doubled]) => (doubled.value === null ? null : counted.value + doubled.value),
});

/** Whether `A` and `B` are one type, as the checker holds them. */
type Same<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;

describe("Parent", () => {
  it("hands each part what it hands of its own message, and joins the causes", () => {
    const [state, caused] = POKED.update(POKED.init(), new Poke());

    assert.deepEqual(state, [2, "started"]);
    assert.deepEqual(caused, [new Placed(1, new Double(5))]);
  });

  it("hands its parts a placed message as it is", () => {
    const [state] = POKED.update([2, "started"], new Placed(1, new Doubled(5, 10)));

    assert.deepEqual(state, [2, 10]);
    assert.equal(POKED.view(state), 12);
  });

  it("holds its own, then what its parts hold", () => {
    assert.deepEqual(POKED.subscriptions(POKED.init()), [
      new Each(Poke),
      new InPlace(0, new Each(Tick)),
      new InPlace(1, new Each(Started)),
    ]);
  });

  it("is typed by the arguments it is made of", () => {
    const typed: Same<
      typeof POKED,
      Parent<
        readonly [number, Doubling],
        Poke,
        Placed<0, Tick> | Placed<1, Started | Doubled>,
        readonly [Placed<0, number>, Placed<1, number | null>],
        number | null,
        Placed<0, never> | Placed<1, Double>
      >
    > = true;
    assert.equal(typed, true);
  });
});

/** What the checker refuses of a parent: never run, only checked. */
export function refused(): void {
  const row = new MachinePair(new Counter(1), new FirstDoubled([5]));
  const holds = [new Each(Poke)];
  const shows = <V>(views: V) => views;
  // A message at a place past the row's end.
  // @ts-expect-error
  new Parent(row, { holds, handed: () => [new Placed(2, new Tick(1))], shows });
  // A message in no place, handed to the parts.
  // @ts-expect-error
  new Parent(row, { holds, handed: () => [new Tick(1)], shows });
  // A view the parts do not give.
  // @ts-expect-error
  new Parent(row, { holds, handed: () => [], shows: (views) => views[2] });
  // A view read as what it is not.
  // @ts-expect-error
  new Parent(row, { holds, handed: () => [], shows: (views) => views[0].value.length });
}
