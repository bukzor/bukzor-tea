import { test } from "node:test";
import { deepStrictEqual } from "node:assert/strict";
import { keydown, type Key, randomInt } from "../src/adapters.ts";
import { app, list, pair } from "../src/program1.ts";
import { none, tag, wrap } from "../src/tea.ts";

const key = (code: string): Key => ({ code, ctrl: false, alt: false, shift: false, meta: false, repeat: false });
const counter0 = { count: 0, step: 1 };

test("a reply two levels down: the envelope is the one hand-written wrap makes", () => {
  const [model0] = app.init;
  const msg = { type: "Panel", value: { type: "Counter", value: { type: "Key", value: key("KeyR") } } } as const;
  deepStrictEqual(app.update(msg, model0), [model0, tag("Panel", tag("Counter", tag("Step", randomInt(1, 10))))]);
  deepStrictEqual(app.subscriptions(model0), tag("Panel", tag("Counter", tag("Key", keydown()))));
});

test("two counters: each message reaches its own child", () => {
  const [m0] = pair.init;
  const [m1] = pair.update({ type: "Right", value: { type: "Key", value: key("ArrowUp") } }, m0);
  deepStrictEqual(m1, { own: {}, children: { Left: counter0, Right: { count: 1, step: 1 } } });
});

test("children by id start and drop with the own state; a late message is ignored", () => {
  const [m0] = list.init;
  const [m1] = list.update({ type: "Add" }, m0);
  const [m2, c2] = list.update({ type: "Row", id: "0", value: { type: "Key", value: key("KeyR") } }, m1);
  deepStrictEqual(m2.children, { Row: { "0": counter0 } });
  deepStrictEqual(c2, wrap({ type: "Row", id: "0" }, tag("Step", randomInt(1, 10))));
  const [m3] = list.update({ type: "Remove", id: "0" }, m2);
  deepStrictEqual(m3.children, { Row: {} });
  deepStrictEqual(list.update({ type: "Row", id: "0", value: { type: "Step", value: 4 } }, m3), [m3, none]);
});
