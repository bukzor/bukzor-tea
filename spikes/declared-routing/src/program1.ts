// Acceptance program 1 with declared routing: a keydown counter, nested two
// levels deep (app > panel > counter), plus a pair and a keyed list.
// Compare spikes/first-order-types/src/{counter,panel,app,keyed}.ts.
import { byId, parent } from "./declared.ts";
import { keydown, randomInt } from "./adapters.ts";
import { none, program, tag } from "./tea.ts";

// The leaf is unchanged from the first-order design: a reply still needs one
// `tag` in the program that asks, since the core cannot know which message a
// number should become.
export type CounterModel = { readonly count: number; readonly step: number };
export type CounterMsg =
  | { readonly type: "Key"; readonly value: import("./adapters.ts").Key }
  | { readonly type: "Step"; readonly value: number };

export const counter = program<CounterModel, CounterMsg>()({
  init: [{ count: 0, step: 1 }, none],
  update: (msg, model) => {
    switch (msg.type) {
      case "Key":
        switch (msg.value.code) {
          case "ArrowUp":
            return [{ ...model, count: model.count + model.step }, none];
          case "ArrowDown":
            return [{ ...model, count: model.count - model.step }, none];
          case "KeyR":
            return [model, tag("Step", randomInt(1, 10))];
          default:
            return [model, none];
        }
      case "Step":
        return [{ ...model, step: msg.value }, none];
    }
  },
  subscriptions: () => tag("Key", keydown()),
});

// Middle: one counter plus a reset. No `tag("Counter", ...)` anywhere.
type PanelMsg = { readonly type: "Reset" };
export const panel = parent<{}, PanelMsg>()({ Counter: counter })({
  init: [{}, none],
  update: (_msg, model) => [{ ...model, children: { Counter: counter.init[0] } }, none],
});

// Outer: one panel, nothing of its own.
export const app = parent<{}>()({ Panel: panel })({ init: [{}, none] });

// A parent with two child counters.
export const pair = parent<{}>()({ Left: counter, Right: counter })({ init: [{}, none] });

// Children by id: the own state lists the ids; the core starts and drops rows.
type ListOwn = { readonly next: number; readonly ids: readonly string[] };
type ListMsg = { readonly type: "Add" } | { readonly type: "Remove"; readonly id: string };
export const list = parent<ListOwn, ListMsg>()({
  Row: byId(counter, (own) => own.ids),
})({
  init: [{ next: 0, ids: [] }, none],
  update: (msg, { own, children }) => {
    switch (msg.type) {
      case "Add":
        return [{ own: { next: own.next + 1, ids: [...own.ids, String(own.next)] }, children }, none];
      case "Remove":
        return [{ own: { ...own, ids: own.ids.filter((id) => id !== msg.id) }, children }, none];
    }
  },
});
