// Type-level checks. Each `@ts-expect-error` is a mistake the types must
// reject; its text is quoted in the README. The `accepted:` cases compile and
// should arguably not.
import { Cmd, type Program, program, run, Sub, variant } from "./tea.ts";
import { keydown, type KeydownSub } from "./adapters/keyboard.ts";
import { random, randomInt, type RandomInt } from "./adapters/random.ts";
import { device, draw, type DeviceSub, type Draw } from "./adapters/gpu.ts";
import * as C from "./counter.ts";
import * as H from "./hand.ts";
import * as D from "./declared-app.ts";
import { parent } from "./declared.ts";

type Equals<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;
const assert = <T extends true>() => {};
type MsgOf<P> = P extends Program<any, infer M, any, any> ? M : never;
type LeavesOf<P> = P extends Program<any, any, infer CL, infer SL> ? [CL, SL] : never;

const keyboard = { keydown: () => () => {} };

// Leaf sets reach the top through two levels, hand-routed and declared alike.
assert<Equals<LeavesOf<typeof H.app>, [RandomInt, KeydownSub]>>();
assert<Equals<LeavesOf<typeof D.app>, [RandomInt, KeydownSub]>>();
// The declared parent's message union is derived, in the constructor-tag envelope.
assert<Equals<MsgOf<typeof D.panel>, { readonly type: "Reset" } | { readonly type: "Counter"; readonly value: C.Msg }>>();
assert<Equals<
  MsgOf<typeof D.list>,
  | { readonly type: "Add" }
  | { readonly type: "Remove"; readonly id: string }
  | { readonly type: "Row"; readonly id: string; readonly value: C.Msg }
>>();

// T2 at `run`, for both versions; inline handlers infer their parameters.
run(H.app, { handlers: { "random/int": (q, reply) => reply(q.max) }, sources: keyboard });
// @ts-expect-error E1: missing handler
run(H.app, { handlers: {}, sources: keyboard });
// @ts-expect-error E2: missing source
run(D.app, { handlers: random, sources: {} });

// E3: a misspelt route, at the constructor.
// @ts-expect-error E3: no such variant
variant<C.Msg>()({ type: "Stp" });

// E4: a route whose payload is not the leaf's reply type.
// @ts-expect-error E4: wrong reply type
Cmd.map(C.KeyPressed, randomInt(1, 10));

// E5: a closure is not a constructor.
// @ts-expect-error E5: closure as route
Cmd.map((n: number) => ({ type: "Step", value: n }) as C.Msg, randomInt(1, 10));

// D1: a misspelt child in a dispatched message, three levels deep.
const h = run(D.app, { handlers: random, sources: keyboard });
h.dispatch({
  type: "Panel",
  // @ts-expect-error D1: no such child
  value: { type: "Countr", value: { type: "Step", value: 3 } },
});

// D2: a misspelt child read from the model.
// @ts-expect-error D2: no such child
export const d2 = (m: typeof D.panel.init[0]) => m.children.Countr;

// D3: an own message named like a child is refused.
type Clash = { readonly type: "Counter" };
// @ts-expect-error D3: own message clashes with a child
parent<{}, Clash>()({ Counter: C.counter });

// accepted: a hand-written node passes as a command, and skips T2.
export const forged: Cmd<C.Msg> = { $: "map", into: { type: "Nope" }, of: { type: "x" } };

// accepted: a program that draws but never lists the device; and one that
// draws to a name no subscription owns. Both type-check; both draws are dropped.
export const blind = program({
  init: [0, draw("main", { angle: 0 })],
  update: (_m: { readonly type: "Noop" }, n: number) => [n, Cmd.none],
  subscriptions: () => Sub.none,
});
export const misnamed = program({
  init: [0, draw("mian", { angle: 0 })],
  update: (_m: { readonly type: "Gpu"; readonly value: unknown }, n: number) => [n, Cmd.none],
  subscriptions: () => Sub.map(variant<{ readonly type: "Gpu"; readonly value: unknown }>()({ type: "Gpu" }), device("main")),
});
assert<Equals<LeavesOf<typeof blind>, [Draw, never]>>();
assert<Equals<LeavesOf<typeof misnamed>, [Draw, DeviceSub]>>();
