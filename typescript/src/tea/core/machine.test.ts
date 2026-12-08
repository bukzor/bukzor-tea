import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Poke, Tick, Tock } from "./fixtures.ts";
import { Each, Placed, equal, isValue, repr } from "./machine.ts";
import { gives } from "./testing.ts";

describe("equal", () => {
  it("tells primitives apart by ===, so true is not 1", () => {
    assert.equal(equal(true, 1), false);
    assert.equal(equal("1", 1), false);
    assert.equal(equal(null, "null"), false);
  });

  it("compares instances by class and fields, arrays as sequences", () => {
    assert.equal(equal([new Tick(1), new Poke()], [new Tick(1), new Poke()]), true);
    assert.equal(equal(new Tick(1), new Tock(1)), false);
    assert.equal(equal(new Tick(1), new Tick(2)), false);
    assert.equal(equal([new Tick(1)], [new Tick(1), new Tick(1)]), false);
  });

  it("compares a class within a value by identity, though two share a name", () => {
    const AnotherTick = class Tick {};

    assert.equal(equal(new Each(Tick), new Each(Tick)), true);
    assert.equal(equal(new Each(Tick), new Each(AnotherTick)), false);
  });
});

describe("isValue", () => {
  it("refuses what holds no value, at any depth", () => {
    const noValues = [{ n: 1 }, new Map(), undefined, Number.NaN, Tick, [new Placed(0, {})]];

    for (const value of noValues) assert.equal(isValue(value), false, repr(value));
  });
});

describe("Each", () => {
  it("gives at each event just what it matches", () => {
    const events = [new Tick(1), new Poke(), new Tock(2)];

    assert.deepEqual(gives(new Each(Tick), events), [new Tick(1), new Tock(2)]);
  });

  it("refuses a class of no events naming it", () => {
    assert.throws(() => new Each(Placed), { name: "AssertionError", message: /^Placed is no/ });
  });
});

describe("Placed", () => {
  it("refuses a place that is no index", () => {
    const refusal = { name: "AssertionError", message: /is in no place/ };

    assert.throws(() => new Placed(-1, new Tick(1)), refusal);
    assert.throws(() => new Placed(0.5, new Tick(1)), refusal);
    // @ts-expect-error: a place is a number, not a boolean
    assert.throws(() => new Placed(true, new Tick(1)), refusal);
  });
});
