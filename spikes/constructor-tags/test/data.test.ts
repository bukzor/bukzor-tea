// Q2 and serializability: commands and subscriptions are plain data.
import { test } from "node:test";
import { deepStrictEqual, notDeepStrictEqual } from "node:assert/strict";
import { Cmd, Sub, variant } from "../src/tea.ts";
import { randomInt } from "../src/adapters/random.ts";
import { keydown, type Key } from "../src/adapters/keyboard.ts";
import * as A from "../src/app.ts";
import * as P from "../src/panel.ts";
import * as C from "../src/counter.ts";
import * as L from "../src/keyed.ts";

const key = (code: string): Key => ({ code, ctrl: false, alt: false, shift: false, meta: false, repeat: false });
const [model0] = A.app.init;
const press = (code: string) => A.Panel(P.Counter(C.KeyPressed(key(code))));

test("a command two levels down is a tree of templates", () => {
  const [, cmd] = A.app.update(press("KeyR"), model0);
  deepStrictEqual(cmd, {
    $: "map",
    into: { type: "Panel" },
    of: { $: "map", into: { type: "Counter" }, of: { $: "map", into: { type: "Step" }, of: { type: "random/int", min: 1, max: 10 } } },
  });
});

test("equality needs no naming discipline: an inline constructor equals the exported one", () => {
  const [, cmd] = A.app.update(press("KeyR"), model0);
  const inline = Cmd.map(
    variant<A.Msg>()({ type: "Panel" }),
    Cmd.map(variant<P.Msg>()({ type: "Counter" }), Cmd.map(variant<C.Msg>()({ type: "Step" }), randomInt(1, 10))),
  );
  deepStrictEqual(cmd, inline);
  notDeepStrictEqual(cmd, Cmd.map(A.Panel, Cmd.map(P.Counter, Cmd.map(C.Step, randomInt(1, 9)))));
});

test("structuredClone round-trips a nested command and subscription", () => {
  const [, cmd] = A.app.update(press("KeyR"), model0);
  deepStrictEqual(structuredClone(cmd), cmd);
  const sub = A.app.subscriptions(model0);
  deepStrictEqual(structuredClone(sub), sub);
});

test("map of none is none at any depth", () => {
  deepStrictEqual(A.app.update(press("ArrowUp"), model0)[1], Cmd.none);
});

test("a constructor builds the message the runtime would", () => {
  deepStrictEqual(A.Panel(P.Counter(C.Step(4))), {
    type: "Panel",
    value: { type: "Counter", value: { type: "Step", value: 4 } },
  });
});

test("keyed children: the bound id is part of the data", () => {
  const subs = L.list.subscriptions(L.list.init[0]);
  deepStrictEqual(subs, {
    $: "batch",
    of: [0, 1].map((id) => ({ $: "map", into: { type: "Counter", id }, of: { $: "map", into: { type: "Key" }, of: { type: "keydown" } } })),
  });
  deepStrictEqual(structuredClone(subs), subs);
  deepStrictEqual(L.CounterAt(1)(C.Step(3)), { type: "Counter", id: 1, value: { type: "Step", value: 3 } });
  const keys = Sub.map(C.KeyPressed, keydown());
  notDeepStrictEqual(Sub.map(L.CounterAt(0), keys), Sub.map(L.CounterAt(1), keys));
});
