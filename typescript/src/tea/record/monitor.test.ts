import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Counter, Tick } from "../core/fixtures.ts";
import type { Machine } from "../core/core.ts";
import { Monitor, monitoring } from "./monitor.ts";
import type { Record } from "./monitor.ts";

describe("Monitor", () => {
  it("records only the monitors named, only while they are monitored", () => {
    const recorded: Record[] = [];
    const [a, b] = [new Monitor("a", new Counter(1)), new Monitor("b", new Counter(1))];
    monitoring(["b"], (record) => recorded.push(record), () => [a.init(), b.init()]);
    b.init();

    assert.deepEqual(recorded.map((r) => r.monitor), ["b"]);
  });

  it("gives what its machine gives, monitored or not", () => {
    const counter = new Counter(1);
    const monitor = new Monitor("m", counter);
    const calls = (m: Machine<number, Tick, number>) => [m.init(), m.update(1, new Tick(1)), m.view(2), m.subscriptions(2)];
    const given = calls(counter);

    assert.deepEqual(calls(monitor), given);
    assert.deepEqual(monitoring(["m"], () => {}, () => calls(monitor)), given);
  });
});
