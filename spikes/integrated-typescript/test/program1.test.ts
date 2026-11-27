// Program 1 under the real loop, hand-routed and declared.
import { test } from "node:test";
import { deepStrictEqual } from "node:assert/strict";
import { Cmd, run } from "../src/tea.ts";
import { byId, parent } from "../src/declared.ts";
import { counter } from "../src/counter.ts";
import * as H from "../src/hand.ts";
import * as D from "../src/declared-app.ts";
import { key, fakes } from "./fakes.ts";

const press = (code: string) => ({ type: "Key", value: key(code) }) as const;

test("declared children write the same command and subscription values as hand routes", () => {
  const hand = H.app.update({ type: "Panel", value: { type: "Counter", value: press("KeyR") } }, H.app.init[0]);
  const decl = D.app.update({ type: "Panel", value: { type: "Counter", value: press("KeyR") } }, D.app.init[0]);
  deepStrictEqual(decl[1], hand[1]);
  deepStrictEqual(decl[1], {
    $: "map", into: { type: "Panel" },
    of: { $: "map", into: { type: "Counter" }, of: { $: "map", into: { type: "Step" }, of: { type: "random/int", min: 1, max: 10 } } },
  });
  deepStrictEqual(structuredClone(decl[1]), hand[1]);
  deepStrictEqual(D.app.subscriptions(D.app.init[0]), H.app.subscriptions(H.app.init[0]));
  deepStrictEqual(D.app.init[1], H.app.init[1]);
});

for (const [name, app] of [["hand", H.app], ["declared", D.app]] as const) {
  test(`${name}: keydown and a reply-producing command route through two levels`, () => {
    const f = fakes();
    const h = run<any, any, any, any>(app, f);
    const count = () => (name === "hand" ? h.model().panel.counter : h.model().children.Panel.children.Counter);
    f.press("ArrowUp");
    deepStrictEqual(count(), { count: 1, step: 1 });
    f.press("KeyR"); // random/int replies max = 10, synchronously, inside the drain
    f.press("ArrowUp");
    deepStrictEqual(count(), { count: 11, step: 10 });
    deepStrictEqual(f.starts(), 1);
    h.stop();
    deepStrictEqual(f.listening(), 0);
    f.press("ArrowUp");
    deepStrictEqual(count().count, 11);
  });
}

test("keyed list: rows start and stop their own sources; a dropped row's late reply is ignored", () => {
  const f = fakes({ async: true });
  const h = run(D.list, f);
  h.dispatch({ type: "Add" });
  h.dispatch({ type: "Add" });
  deepStrictEqual(f.starts(), 2); // one source per row: identity includes the id in the route
  f.press("KeyR"); // both rows ask; replies held
  h.dispatch({ type: "Remove", id: "0" });
  deepStrictEqual(f.listening(), 1);
  f.flush();
  deepStrictEqual(h.model().children.Row, { "1": { count: 0, step: 10 } });
  h.stop();
});

// A list whose ids the user names, so an id can come back.
type Named = { readonly type: "Add"; readonly id: string } | { readonly type: "Remove"; readonly id: string };
const named = parent<{ readonly ids: readonly string[] }, Named>()({ Row: byId(counter, (own) => own.ids) })({
  init: [{ ids: [] }, Cmd.none],
  update: (msg, { own, children }) => [
    { own: { ids: msg.type === "Add" ? [...own.ids, msg.id] : own.ids.filter((id) => id !== msg.id) }, children },
    Cmd.none,
  ],
});

test("keyed list: an id removed and added again receives the old row's late reply", () => {
  const f = fakes({ async: true });
  const h = run(named, f);
  h.dispatch({ type: "Add", id: "a" });
  f.press("KeyR"); // row "a" asks for a step; the reply is held
  h.dispatch({ type: "Remove", id: "a" });
  h.dispatch({ type: "Add", id: "a" }); // a new row, fresh from init
  deepStrictEqual(h.model().children.Row, { a: { count: 0, step: 1 } });
  f.flush(); // the old row's reply carries only {type: "Row", id: "a"}
  deepStrictEqual(h.model().children.Row, { a: { count: 0, step: 10 } });
  h.stop();
});
