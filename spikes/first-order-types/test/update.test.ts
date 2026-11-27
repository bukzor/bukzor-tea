import { test } from "node:test";
import { deepStrictEqual, notDeepStrictEqual } from "node:assert/strict";
import { none, tag } from "../src/tea.ts";
import { randomInt } from "../src/adapters/random.ts";
import { app } from "../src/app.ts";
import type { Key } from "../src/adapters/keyboard.ts";

const key = (code: string): Key => ({
  code,
  ctrl: false,
  alt: false,
  shift: false,
  meta: false,
  repeat: false,
});
const [model0] = app.init;
const keyMsg = (code: string) =>
  ({
    type: "Panel",
    value: { type: "Counter", value: { type: "Key", value: key(code) } },
  }) as const;

test("a reply-producing command, two levels down, is plain comparable data", () => {
  deepStrictEqual(app.update(keyMsg("KeyR"), model0), [
    model0,
    tag("Panel", tag("Counter", tag("Step", randomInt(1, 10)))),
  ]);
  deepStrictEqual(tag("Panel", tag("Step", randomInt(1, 10))), {
    $: "tag",
    into: { type: "Panel" },
    of: { $: "tag", into: { type: "Step" }, of: { type: "random/int", min: 1, max: 10 } },
  });
});

test("equality distinguishes routes and payloads", () => {
  notDeepStrictEqual(
    tag("Panel", randomInt(1, 10)),
    tag("Panel", randomInt(1, 9)),
  );
  notDeepStrictEqual(tag("Panel", randomInt(1, 10)), tag("Other", randomInt(1, 10)));
});

test("the reply message updates the innermost model", () => {
  const step = {
    type: "Panel",
    value: { type: "Counter", value: { type: "Step", value: 4 } },
  } as const;
  const [m1] = app.update(step, model0);
  deepStrictEqual(app.update(keyMsg("ArrowUp"), m1), [
    { panel: { counter: { count: 4, step: 4 } } },
    none,
  ]);
});

test("subscriptions are comparable across models", () => {
  deepStrictEqual(
    app.subscriptions(model0),
    app.subscriptions({ panel: { counter: { count: 9, step: 2 } } }),
  );
});
