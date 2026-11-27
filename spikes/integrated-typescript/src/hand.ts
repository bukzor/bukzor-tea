// Acceptance program 1 with hand-written routes: app > panel > counter.
import { Cmd, Sub, program, variant } from "./tea.ts";
import * as C from "./counter.ts";

export type PanelModel = { readonly counter: C.Model };
export type PanelMsg = { readonly type: "Counter"; readonly value: C.Msg } | { readonly type: "Reset" };
export const Counter = variant<PanelMsg>()({ type: "Counter" });

const [counter0, counterCmd0] = C.counter.init;

export const panel = program({
  init: [{ counter: counter0 }, Cmd.map(Counter, counterCmd0)],
  update: (msg: PanelMsg, model: PanelModel) => {
    switch (msg.type) {
      case "Counter": {
        const [counter, c] = C.counter.update(msg.value, model.counter);
        return [{ counter }, Cmd.map(Counter, c)];
      }
      case "Reset":
        return [{ counter: counter0 }, Cmd.map(Counter, counterCmd0)];
    }
  },
  subscriptions: (model: PanelModel) => Sub.map(Counter, C.counter.subscriptions(model.counter)),
});

export type AppModel = { readonly panel: PanelModel };
export type AppMsg = { readonly type: "Panel"; readonly value: PanelMsg };
export const Panel = variant<AppMsg>()({ type: "Panel" });

const [panel0, panelCmd0] = panel.init;

export const app = program({
  init: [{ panel: panel0 }, Cmd.map(Panel, panelCmd0)],
  update: (msg: AppMsg, model: AppModel) => {
    const [next, c] = panel.update(msg.value, model.panel);
    return [{ panel: next }, Cmd.map(Panel, c)];
  },
  subscriptions: (model: AppModel) => Sub.map(Panel, panel.subscriptions(model.panel)),
});
