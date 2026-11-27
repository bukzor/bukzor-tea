// Outer program: one panel. The counter is two levels down.
import { program, tag } from "./tea.ts";
import * as Panel from "./panel.ts";

export type Model = { readonly panel: Panel.Model };
export type Msg = { readonly type: "Panel"; readonly value: Panel.Msg };

const [panel0, panelCmd0] = Panel.panel.init;

export const app = program<Model, Msg>()({
  init: [{ panel: panel0 }, tag("Panel", panelCmd0)],
  update: (msg, model) => {
    const [panel, cmd] = Panel.panel.update(msg.value, model.panel);
    return [{ panel }, tag("Panel", cmd)];
  },
  subscriptions: (model) =>
    tag("Panel", Panel.panel.subscriptions(model.panel)),
});
