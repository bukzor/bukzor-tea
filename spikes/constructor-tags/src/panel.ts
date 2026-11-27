// Middle program: one counter plus a reset.
import { Cmd, Sub, program, variant } from "./tea.ts";
import * as C from "./counter.ts";

export type Model = { readonly counter: C.Model };
export type Msg =
  | { readonly type: "Counter"; readonly value: C.Msg }
  | { readonly type: "Reset" };

export const Counter = variant<Msg>()({ type: "Counter" });

const [counter0, counterCmd0] = C.counter.init;

export const panel = program({
  init: [{ counter: counter0 }, Cmd.map(Counter, counterCmd0)],
  update: (msg: Msg, model: Model) => {
    switch (msg.type) {
      case "Counter": {
        const [counter, cmd] = C.counter.update(msg.value, model.counter);
        return [{ counter }, Cmd.map(Counter, cmd)];
      }
      case "Reset":
        return [{ counter: counter0 }, Cmd.none];
    }
  },
  subscriptions: (model: Model) => Sub.map(Counter, C.counter.subscriptions(model.counter)),
});
