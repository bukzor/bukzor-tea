// Q2: how close does the Elm-style branch get to "plain equality on update's
// return value"?
import { test } from "node:test";
import assert from "node:assert/strict";
import { Cmd, Sub, simulate } from "../src/tea.ts";
import { randomInt } from "../src/random.ts";
import { onKeydown, type Key } from "../src/keyboard.ts";
import * as C from "../src/counter.ts";
import * as P from "../src/pair.ts";
import * as A from "../src/app.ts";

const key = (code: string): Key => ({ code, ctrl: false, alt: false, shift: false, meta: false, repeat: false });
const c0: C.Model = { count: 0, step: 1 };
const p0: P.Model = { left: c0, right: c0 };

test("plain equality: innermost update, command with a reply", () => {
  assert.deepEqual(C.counter.update(C.KeyPressed(key("KeyR")), c0), [c0, randomInt(1, 5, C.GotStep)]);
});

test("plain equality: two levels up, map nodes compare by function reference", () => {
  const msg = A.Pair(P.Left(C.KeyPressed(key("KeyR"))));
  assert.deepEqual(A.app.update(msg, { pair: p0 }), [
    { pair: p0 },
    Cmd.map(A.Pair, Cmd.map(P.Left, randomInt(1, 5, C.GotStep))),
  ]);
});

test("plain equality distinguishes routing: Left is not Right", () => {
  const [, cmd] = P.pair.update(P.Left(C.KeyPressed(key("KeyR"))), p0);
  assert.notDeepEqual(cmd, Cmd.map(P.Right, randomInt(1, 5, C.GotStep)));
});

test("plain equality on subscriptions", () => {
  assert.deepEqual(
    A.app.subscriptions({ pair: p0 }),
    Sub.map(A.Pair, Sub.batch(Sub.map(P.Left, onKeydown(C.KeyPressed)), Sub.map(P.Right, onKeydown(C.KeyPressed)))),
  );
});

test("plain equality fails for an equivalent inline closure", () => {
  const inline = randomInt(1, 5, (step) => ({ type: "GotStep", step }) as const);
  assert.notDeepEqual(randomInt(1, 5, C.GotStep), inline);
});

test("test interpreter: run the nested command against a fake, compare messages", () => {
  const [, cmd] = A.app.update(A.Pair(P.Right(C.KeyPressed(key("KeyR")))), { pair: p0 });
  assert.deepEqual(simulate(cmd, { "random/int": (q) => q.max }), [A.Pair(P.Right(C.GotStep(5)))]);
});
