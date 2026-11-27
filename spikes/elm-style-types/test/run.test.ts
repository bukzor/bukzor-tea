// Runtime: program 1 end to end in Node, with fake keydown and random.
import { test } from "node:test";
import assert from "node:assert/strict";
import { run, type Reply } from "../src/tea.ts";
import type { Key, KeydownSub } from "../src/keyboard.ts";
import type { RandomInt } from "../src/random.ts";
import { app } from "../src/app.ts";

const key = (code: string): Key => ({ code, ctrl: false, alt: false, shift: false, meta: false, repeat: false });

const harness = () => {
  const listeners = new Set<Reply<Key>>();
  let starts = 0;
  const log: string[] = [];
  const h = run(app, {
    handlers: { "random/int": (q: RandomInt, reply: Reply<number>) => reply(q.max) },
    sources: {
      keydown: (_s: KeydownSub, reply: Reply<Key>) => {
        starts++;
        listeners.add(reply);
        return () => listeners.delete(reply);
      },
    },
    observe: (msg) => log.push(JSON.stringify(msg)),
  });
  const press = (code: string) => listeners.forEach((l) => l(key(code)));
  return { h, press, listeners, starts: () => starts, log };
};

test("two nested counters share one keydown source and both receive keys", () => {
  const t = harness();
  assert.equal(t.starts(), 1);
  t.press("ArrowUp");
  assert.deepEqual(t.h.model(), { pair: { left: { count: 1, step: 1 }, right: { count: 1, step: 1 } } });
});

test("innermost command replies and the reply is routed back two levels", () => {
  const t = harness();
  t.press("KeyR");
  t.press("ArrowUp");
  assert.deepEqual(t.h.model(), { pair: { left: { count: 5, step: 5 }, right: { count: 5, step: 5 } } });
  assert.deepEqual(t.log.slice(-2), [
    '{"type":"Pair","msg":{"type":"Left","msg":{"type":"Key","key":{"code":"ArrowUp","ctrl":false,"alt":false,"shift":false,"meta":false,"repeat":false}}}}',
    '{"type":"Pair","msg":{"type":"Right","msg":{"type":"Key","key":{"code":"ArrowUp","ctrl":false,"alt":false,"shift":false,"meta":false,"repeat":false}}}}',
  ]);
});

test("stop tears down the shared source", () => {
  const t = harness();
  t.h.stop();
  assert.equal(t.listeners.size, 0);
  t.press("ArrowUp");
  assert.deepEqual(t.h.model(), { pair: { left: { count: 0, step: 1 }, right: { count: 0, step: 1 } } });
});
