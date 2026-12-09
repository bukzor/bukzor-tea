import assert from "node:assert/strict";
import { describe, it } from "node:test";

import * as fixtures from "../core/fixtures.ts";
import { Counter, Tick } from "../core/fixtures.ts";
import { Monitor, Showed, Updated } from "./monitor.ts";
import { records } from "./testing.ts";
import { Divergence, asJson, fromJson, replay } from "./trace.ts";
import { vocabulary } from "./wire.ts";

describe("a trace", () => {
  it("writes a record as a line of JSON, as Python does, and reads it back", () => {
    const counted = new Updated("counter", new Tick(1), []);
    const line = asJson(counted);

    assert.equal(
      line,
      '{"Updated": {"monitor": "counter", "message": {"Tick": {"n": 1}}, "caused": []}}',
    );
    assert.deepEqual(fromJson(line, vocabulary(fixtures)), counted);
  });
});

describe("replay", () => {
  it("names each record the machine does not reproduce", () => {
    const trace = records(new Monitor("counter", new Counter(1)), [new Tick(1)], "counter");

    assert.deepEqual([...replay(new Counter(1), trace)], []);
    assert.deepEqual([...replay(new Counter(2), trace)], [new Divergence(new Showed("counter", 1), 2)]);
  });

  it("refuses records of two monitors", () => {
    const both = new Monitor("outer", new Monitor("inner", new Counter(1)));
    const trace = records(both, [new Tick(1)], "outer", "inner");

    assert.throws(() => [...replay(new Counter(1), trace)], {
      name: "AssertionError",
      message: /\["inner","outer"\]/,
    });
  });
});
