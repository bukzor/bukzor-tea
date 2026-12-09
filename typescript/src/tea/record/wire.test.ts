import assert from "node:assert/strict";
import { describe, it } from "node:test";

import * as fixtures from "../core/fixtures.ts";
import { Placed, Sampled, Time } from "../core/core.ts";
import { Tick } from "../core/fixtures.ts";
import { Vocabulary, decode, encode, same, vocabulary } from "./wire.ts";

/** A class of the same bare name as `Tick`. */
const Elsewhere = {
  Tick: class Tick {
    readonly m: number;

    constructor(m: number) {
      this.m = m;
    }
  },
};

describe("same", () => {
  it("holds false unlike 0", () => {
    assert.equal(same(false, 0), false);
    assert.equal(same([1, "a"], [1, "a"]), true);
  });
});

describe("encode", () => {
  it("writes a class as its bare name and reads it back", () => {
    const sampled = new Sampled(Time, Tick);

    assert.deepEqual(encode(sampled), {
      Sampled: { source: { Time: null }, at: { Tick: null } },
    });
    assert.deepEqual(decode(encode(sampled), new Vocabulary({ Sampled, Time, Tick })), sampled);
  });

  it("refuses what it does not write and says what it writes", () => {
    for (const value of [0.5, new Map(), { n: 1 }, undefined, () => 1]) {
      assert.throws(() => encode(value), { name: "AssertionError", message: /writes null/ });
    }
  });
});

describe("decode", () => {
  it("refuses a field its constructor does not take, or takes in another order", () => {
    class Halved {
      readonly n: number;
      readonly half: number;

      constructor(n: number) {
        this.n = n;
        this.half = n / 2;
      }
    }
    class Backwards {
      readonly a: number;
      readonly b: number;

      constructor(b: number, a: number) {
        this.a = a;
        this.b = b;
      }
    }
    const known = new Vocabulary({ Halved, Backwards });

    assert.throws(() => decode({ Halved: { n: 2, half: 7 } }, known), /Halved's constructor/);
    assert.throws(() => decode({ Backwards: { a: 1, b: 2 } }, known), /Backwards's constructor/);
  });
});

describe("vocabulary", () => {
  it("reads an instance of a class a module exports by its bare name", () => {
    assert.deepEqual(decode({ Tick: { n: 1 } }, vocabulary(fixtures)), new Tick(1));
  });

  it("refuses a name outside it and says which, though an object holds it", () => {
    assert.throws(() => decode({ constructor: {} }, vocabulary()), /holds constructor, which/);
  });

  it("refuses two classes of one name when it is given", () => {
    assert.throws(() => vocabulary(fixtures, Elsewhere), /named Tick.* by its place/);
  });

  it("reads what is in a place in that place's vocabulary", () => {
    const known = new Vocabulary({ Placed }, [
      new Vocabulary({ Tick }),
      new Vocabulary({ Tick: Elsewhere.Tick }),
    ]);
    const pair = [new Placed(0, new Tick(1)), new Placed(1, new Elsewhere.Tick(2))];

    assert.deepEqual(decode(encode(pair), known), pair);
  });

  it("reads a name in no place as the one class its places read it as", () => {
    const tick = new Vocabulary({ Tick });
    const known = new Vocabulary({}, [tick, new Vocabulary({}, [new Vocabulary({}), tick])]);

    assert.deepEqual(decode({ Tick: { n: 1 } }, known), new Tick(1));
  });

  it("refuses a name in no place its places read as two classes", () => {
    const known = new Vocabulary({}, [
      new Vocabulary({ Tick }),
      new Vocabulary({ Tick: Elsewhere.Tick }),
    ]);

    assert.throws(() => decode({ Tick: { n: 1 } }, known), /Tick in no place.* rename one/);
  });
});
