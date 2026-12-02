// The pump has no traces to answer to; these run it with fakes for every part.
import assert from "node:assert/strict";
import { test } from "node:test";

import { ask } from "../src/ask.ts";
import { canvas, key, type View } from "../src/canvas.ts";
import type { Data } from "../src/data.ts";
import type { Msg, Program } from "../src/program.ts";
import { pump } from "../src/pump.ts";

/** Holds each scheduled drain until the test runs it. */
function fakeScheduler() {
  const tasks: (() => void)[] = [];
  const flush = () => {
    while (tasks.length > 0) tasks.shift()!();
  };
  return { tasks, flush, schedule: (task: () => void) => void tasks.push(task) };
}

test("canvas: a key-down reaches a drawn frame, and frames run only while running", () => {
  const { tasks, flush, schedule } = fakeScheduler();
  let now = 5000;
  let frames = false; // the fake requestAnimationFrame loop
  const drawn: View[] = [];
  const app = pump(canvas, {
    level: () => ({ now }),
    subscriptions: (next) => void (frames = next?.includes("frames") ?? false),
    view: (next) => void (next && drawn.push(next)),
    schedule,
  });
  const frame = () => frames && app.refresh();

  flush();
  assert.deepEqual(drawn, [{ time: 0, help: false }]);
  app.dispatch(key("resume"));
  assert.equal(tasks.length, 1, "appending schedules a drain and calls nothing");
  flush();
  assert.ok(frames);
  assert.equal(drawn.length, 1, "the view did not change, so nothing is drawn");
  now = 5016;
  frame();
  flush();
  assert.deepEqual(drawn.at(-1), { time: 16, help: false });
  now = 5040;
  app.dispatch(key("toggle"));
  flush();
  assert.ok(!frames);
  assert.deepEqual(drawn.at(-1), { time: 40, help: false });
  now = 9000;
  app.refresh();
  flush();
  assert.equal(drawn.length, 3, "paused: a later clock draws nothing");
  app.dispatch(key("step"));
  flush();
  assert.deepEqual(drawn.at(-1), { time: 56, help: false });
});

test("ask: commands are performed in order, and a reply made at once is a later arrival", () => {
  const { flush, schedule } = fakeScheduler();
  const performed: Data[] = [];
  const totals: Data[] = [];
  const app = pump(ask, {
    level: () => null,
    interpret: (request, answer) => {
      performed.push(request);
      const { double } = request as { double?: number };
      if (double !== undefined) answer(2 * double);
    },
    view: (next) => void totals.push(next?.total ?? null),
    schedule,
  });
  app.dispatch({ route: "/ask", value: 5 });
  flush();
  assert.deepEqual(performed, ["hello", { double: 5 }, { log: 5 }]);
  assert.deepEqual(totals, [10], "reconciled once the queue was empty; total 0 was skipped");
});

test("fail-stop: a throw stops the pump, withdraws its level-outputs, and reaches the scheduler", () => {
  const { tasks, flush, schedule } = fakeScheduler();
  const boom: Program<number, Msg<"/boom", null>, null> = {
    init: [0, []],
    update: () => {
      throw new Error("boom");
    },
    subscriptions: () => ["frames"],
    view: (n) => n,
  };
  const placed: [string, Data | undefined][] = [];
  const app = pump(boom, {
    level: () => null,
    subscriptions: (next) => void placed.push(["subscriptions", next]),
    view: (next) => void placed.push(["view", next]),
    schedule,
  });
  flush();
  app.dispatch({ route: "/boom", value: null });
  app.refresh();
  assert.throws(flush, /boom/);
  assert.deepEqual(placed, [
    ["subscriptions", ["frames"]],
    ["view", 0],
    ["subscriptions", undefined],
    ["view", undefined],
  ]);
  app.refresh();
  assert.equal(tasks.length, 0, "a stopped pump drops what is appended");
});
