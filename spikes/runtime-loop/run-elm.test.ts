// The Elm-style branch: only what differs from run.test.ts.
import { test } from "node:test";
import assert from "node:assert/strict";
import { batch, map, none, run, type Desc, type Reply, type Source } from "./run-elm.ts";

const live = new Map<Desc, Reply>();
const keydown: Source = (sub, reply) => (live.set(sub, reply), () => live.delete(sub));

test("elm: a reply goes through each map innermost first", () => {
  const msgs: unknown[] = [];
  const now = { type: "now", value: "k" };
  run(
    { init: [0, map("p", (x) => ({ parent: x }), map("c", (x) => ({ child: x }), now))], update: (m, n) => (msgs.push(m), [n, none]), subscriptions: () => none },
    { handlers: { now: (c, r) => r(c.value) }, sources: {} },
  );
  assert.deepEqual(msgs, [{ parent: { child: "k" } }]);
});

test("elm: a live subscription routes through the newest closure, not the one it started with", () => {
  live.clear();
  const msgs: unknown[] = [];
  const h = run(
    { init: [0, none], update: (m, n) => (msgs.push(m), [typeof m === "number" ? n : n + 1, none]), subscriptions: (n) => map("key", () => n, { type: "keydown" }) },
    { handlers: {}, sources: { keydown } },
  );
  h.dispatch("bump");
  const [reply] = [...live.values()];
  reply!("k");
  assert.equal(live.size, 1);
  assert.deepEqual(msgs, ["bump", 1]);
});

test("elm: without distinct keys, two children's subscriptions collapse and one child goes deaf", () => {
  live.clear();
  const msgs: unknown[] = [];
  run(
    { init: [0, none], update: (m, n) => (msgs.push(m), [n, none]), subscriptions: () => batch(map("", (x) => ["left", x], { type: "keydown" }), map("", (x) => ["right", x], { type: "keydown" })) },
    { handlers: {}, sources: { keydown } },
  );
  for (const reply of live.values()) reply("k");
  assert.deepEqual(msgs, [["right", "k"]]);
});
