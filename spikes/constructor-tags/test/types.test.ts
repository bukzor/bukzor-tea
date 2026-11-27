// Compile-time checks (T2, T3), run by `tsc --noEmit`.
import { test } from "node:test";
import type { Cmd, Sub, Eff } from "../src/tea.ts";
import type { KeydownSub, Key } from "../src/adapters/keyboard.ts";
import type { RandomInt } from "../src/adapters/random.ts";
import { app } from "../src/app.ts";
import { list } from "../src/keyed.ts";

type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;
const assert = <T extends true>(_: T) => {};
type CE<P> = P extends { update: (...a: never[]) => readonly [unknown, Cmd<unknown, infer E extends Eff>] } ? E : never;
type SE<P> = P extends { subscriptions: (m: never) => Sub<unknown, infer E extends Eff> } ? E : never;

test("effects infer through two levels of map, no annotations", () => {
  assert<Equal<CE<typeof app>, Eff<RandomInt, number>>>(true);
  assert<Equal<SE<typeof app>, Eff<KeydownSub, Key>>>(true);
  assert<Equal<SE<typeof list>, Eff<KeydownSub, Key>>>(true);
});
