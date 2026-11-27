import assert from "node:assert/strict";
import { test } from "node:test";
import { setTimeout as sleep } from "node:timers/promises";
import { start } from "../src/main.ts";
import { proxies, type Port, type ToEffects, type ToUpdate } from "../src/split.ts";

for (const flavor of ["fo", "elm"] as const) {
  test(`${flavor}: nested program runs with update in a worker`, async () => {
    const s = start(flavor);
    try {
      await s.untilView((v) => v === "child: count=6 rolls=4,4,4");
      const before = await s.ask("stats");
      assert.equal(before.pending, 1, "the `never` command is still awaited");
      assert.equal(before.live, 0, "the subscription stopped once count reached its limit");
      assert.equal(s.effects.counts.everyStopped, 1);

      const after = await s.ask("stop");
      assert.deepEqual([after.pending, after.live], [0, 0]);
      await sleep(10); // cancel travels on the split port, stats on the control port
      assert.equal(s.effects.counts.neverCancelled, 1, "stop cancelled the in-flight command");
      assert.equal(s.server.running(), 0);
    } finally {
      await s.close();
    }
  });
}

function fakePort() {
  const sent: ToEffects[] = [];
  let deliver: (m: ToUpdate) => void = () => {};
  const port: Port<ToUpdate, ToEffects> = {
    postMessage: (m) => void sent.push(m),
    on: (_e, f) => (deliver = f),
  };
  return { port, sent, deliver: (m: ToUpdate) => deliver(m) };
}

test("a reply that crosses a cancel in flight is dropped, not dispatched", () => {
  const f = fakePort();
  const p = proxies(f.port, ["random"], []);
  const got: unknown[] = [];
  const cancel = p.handlers.random!({ type: "random" }, (r: unknown) => got.push(r));
  assert.deepEqual(f.sent, [{ kind: "cmd", id: 0, cmd: { type: "random" } }]);
  cancel!();
  f.deliver({ kind: "reply", id: 0, value: 4 });
  assert.deepEqual(got, []);
  assert.deepEqual(p.stats(), { pending: 0, live: 0, dropped: 1 });
});

test("a command that never replies holds its reply closure until cancelled", () => {
  const f = fakePort();
  const p = proxies(f.port, ["never"], []);
  for (let i = 0; i < 3; i++) p.handlers.never!({ type: "never" }, () => {});
  assert.equal(p.stats().pending, 3);
});
