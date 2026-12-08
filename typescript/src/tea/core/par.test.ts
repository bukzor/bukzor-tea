import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Counter, FirstDoubled, Poke, Tick, Witness } from "./fixtures.ts";
import { Each, Placed } from "./machine.ts";
import { InPlace, MachinePair, MachineParallel } from "./par.ts";
import { begin } from "./run.ts";
import { gives } from "./testing.ts";

describe("InPlace", () => {
  it("gives what its subscription gives at events in no place or its own, nested", () => {
    const inSecondFirst = new InPlace(1, new InPlace(0, new Each(Tick)));
    const events = [
      new Tick(1),
      new Placed(0, new Tick(2)),
      new Placed(1, new Placed(0, new Tick(3))),
      new Placed(1, new Tick(4)),
    ];

    assert.deepEqual(gives(inSecondFirst, events), [
      new Placed(1, new Placed(0, new Tick(1))),
      new Placed(1, new Placed(0, new Tick(3))),
      new Placed(1, new Placed(0, new Tick(4))), // in no place, within the second
    ]);
  });
});

/** A row of four of one type: the checker knows each place only as a `number`. */
function fourCounters(): MachineParallel<Counter[]> {
  return new MachineParallel(...Array.from({ length: 4 }, () => new Counter(1)));
}

describe("what the run of a row asserts", () => {
  it("refuses a message at no place of the row", () => {
    const row = fourCounters();

    assert.throws(() => row.update(row.init(), new Placed(4, new Tick(1))), {
      name: "AssertionError",
      message: /^Placed\(place=4, value=Tick\(n=1\)\) is at no place/,
    });
  });

  it("refuses a state of another row", () => {
    const row = fourCounters();

    assert.throws(() => row.view([0, 0, 0]), {
      name: "AssertionError",
      message: /^\[0, 0, 0\] is no state/,
    });
  });

  it("drops an event the world gives past the row, as none holds it", () => {
    let [run] = begin(fourCounters());
    [run] = run.step(new Placed(4, new Tick(1)));
    const [, outputs] = run.step(new Placed(3, new Tick(2)));

    assert.deepEqual(
      outputs.at(-1)?.view,
      [0, 0, 0, 1].map((n, i) => new Placed(i, n)),
    );
  });
});

/**
 * What the checker refuses of a row, of parts of any types: a message at a
 * place past the row, at an index it cannot read, or of another part's type,
 * to any length. `pnpm check` holds each line to its refusal; it never runs.
 */
export function refusedByTheChecker(index: number): void {
  const pair = new MachinePair(new Counter(1), new FirstDoubled([1]));
  const four = new MachineParallel(new Counter(1), new Counter(2), new Counter(3), new Witness());

  // @ts-expect-error: a place past the row
  pair.update(pair.init(), new Placed(2, new Tick(1)));
  // @ts-expect-error: an index the checker cannot read
  pair.update(pair.init(), new Placed(index, new Tick(1)));
  // @ts-expect-error: another part's message
  pair.update(pair.init(), new Placed(0, new Poke()));
  // @ts-expect-error: another part's message, in a row of four unlike parts
  four.update(four.init(), new Placed(2, new Poke()));
}
