import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { basename } from "node:path";
import { test } from "node:test";

import { canvas } from "../src/canvas.ts";
import { equal } from "../src/data.ts";
import { programs, replay, replayFile, traceFiles } from "../src/replay.ts";

const traces = traceFiles();

test("every program has a trace, and every trace a program", () => {
  const named = new Set(traces.map(({ program }) => program));
  assert.deepEqual([...named].sort(), Object.keys(programs).sort());
});

for (const { program, path } of traces) {
  test(`replays ${program}/traces/${basename(path)}`, () => assert.equal(replayFile(path), null));
}

test("a corrupted trace fails at its line, naming the part and both values", () => {
  const path = traces.find(({ program }) => program === "canvas")!.path;
  const lines = readFileSync(path, "utf8").split("\n");
  lines[6] = lines[6]!.replace('"time": 56', '"time": 57');
  assert.deepEqual(replay(canvas, lines.join("\n")), {
    line: 7,
    part: "view",
    trace: { time: 57, help: false },
    step: { time: 56, help: false },
  });
});

test("equality is the spec's, not the host's", () => {
  assert.ok(!equal(true, 1));
  assert.ok(!equal(null, 0));
  assert.ok(!equal("1", 1));
  assert.ok(!equal([], {}));
  assert.ok(!equal([1, 2], [2, 1]));
  assert.ok(!equal([1], [1, 1]));
  assert.ok(!equal({ a: 1 }, { a: 1, b: 1 }));
  assert.ok(!equal({ a: 1, b: 1 }, { a: 1, c: 1 }));
  assert.ok(!equal({ a: null }, {}));
  assert.ok(!equal(JSON.parse('{"__proto__": {}}'), { b: {} })); // an own key, not an inherited one
  assert.ok(equal({ a: [1, { b: "x" }], c: null }, { c: null, a: [1, { b: "x" }] }));
});
