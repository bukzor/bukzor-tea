// Middle program: one counter plus a reset.
import { none, program, tag } from "./tea.ts";
import * as Counter from "./counter.ts";

export type Model = { readonly counter: Counter.Model };
export type Msg =
  | { readonly type: "Counter"; readonly value: Counter.Msg }
  | { readonly type: "Reset" };

const [counter0, counterCmd0] = Counter.counter.init;

export const panel = program<Model, Msg>()({
  init: [{ counter: counter0 }, tag("Counter", counterCmd0)],
  update: (msg, model) => {
    switch (msg.type) {
      case "Counter": {
        const [counter, cmd] = Counter.counter.update(msg.value, model.counter);
        return [{ counter }, tag("Counter", cmd)];
      }
      case "Reset":
        return [{ counter: counter0 }, none];
    }
  },
  subscriptions: (model) =>
    tag("Counter", Counter.counter.subscriptions(model.counter)),
});
