// Type-level checks: what each level infers, T2 across two adapters, and the
// errors a user meets. Each expected error's text is quoted in the README.
import { keyboard, type KeydownSub, random, type RandomInt } from "./adapters.ts";
import { byId, parent } from "./declared.ts";
import { app, counter, list, pair, panel } from "./program1.ts";
import { type CmdLeafOf, type MessageOf, none, run, type SubLeafOf } from "./tea.ts";

type Equals<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;
const assert = <T extends true>() => {};

// Leaf sets propagate through two levels of declared children.
assert<Equals<CmdLeafOf<typeof app>, RandomInt>>();
assert<Equals<SubLeafOf<typeof app>, KeydownSub>>();
// The derived message union: no hand-written envelope types.
assert<Equals<
  MessageOf<typeof pair>,
  | { readonly type: "Left"; readonly value: MessageOf<typeof counter> }
  | { readonly type: "Right"; readonly value: MessageOf<typeof counter> }
>>();
assert<Equals<
  MessageOf<typeof list>,
  | { readonly type: "Add" }
  | { readonly type: "Remove"; readonly id: string }
  | { readonly type: "Row"; readonly id: string; readonly value: MessageOf<typeof counter> }
>>();

// T2 + F10: handlers from two adapters; dropping one fails at `run`.
export const ok = run(app, { handlers: { ...random }, sources: { ...keyboard } });
// @ts-expect-error D1: missing handler
run(app, { handlers: {}, sources: { ...keyboard } });

// D2: a misspelt child in a dispatched message, three levels deep.
ok.dispatch({
  type: "Panel",
  // @ts-expect-error D2: wrong child name
  value: { type: "Countr", value: { type: "Step", value: 3 } },
});

// D3: a misspelt child when reading the model.
// @ts-expect-error D3: no such child
export const d3 = (m: typeof panel.init[0]) => m.children.Countr;

// D4: an own message whose tag is also a child's name is not refused here
// (effect-tea refuses it with `NoClash`): the child wins at runtime.
type Clash = { readonly type: "Counter" };
export const clash = parent<{}, Clash>()({ Counter: counter })({
  init: [{}, none],
  update: (_m, model) => [model, none],
});

// `byId`'s `ids` takes its parameter type from `parent<Own>()`, unannotated.
export const d5 = parent<{ ids: readonly string[] }>()({ Row: byId(counter, (own) => own.ids) });
