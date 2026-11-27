// Compile-time checks that the leaf sets were inferred, not widened.
import type { Program } from "./tea.ts";
import type { KeydownSub } from "./adapters/keyboard.ts";
import type { RandomInt } from "./adapters/random.ts";
import { counter } from "./counter.ts";
import { panel } from "./panel.ts";
import { app } from "./app.ts";

type Equal<A, B> =
  (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2
    ? true
    : false;
type Leaves<P> =
  P extends Program<infer _M, infer _Msg, infer CL, infer SL> ? [CL, SL] : never;
const assert = <T extends true>() => {};

assert<Equal<Leaves<typeof counter>, [RandomInt, KeydownSub]>>();
assert<Equal<Leaves<typeof panel>, [RandomInt, KeydownSub]>>();
assert<Equal<Leaves<typeof app>, [RandomInt, KeydownSub]>>();

import { list } from "./keyed.ts";
assert<Equal<Leaves<typeof list>, [RandomInt, KeydownSub]>>();

import { batch, none, tag, type Cmd } from "./tea.ts";
import { randomInt } from "./adapters/random.ts";
const mixed = batch(none, tag("Step", randomInt(1, 2)), tag("Other", randomInt(3, 4)));
assert<
  Equal<
    typeof mixed,
    Cmd<{ type: "Step"; value: number } | { type: "Other"; value: number }, RandomInt>
  >
>();
