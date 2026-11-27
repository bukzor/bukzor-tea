// Outer program: one panel. The counter is two levels down.
import { Cmd, Sub, program, variant } from "./tea.ts";
import * as P from "./panel.ts";

export type Model = { readonly panel: P.Model };
export type Msg = { readonly type: "Panel"; readonly value: P.Msg };

export const Panel = variant<Msg>()({ type: "Panel" });

const [panel0, panelCmd0] = P.panel.init;

export const app = program({
  init: [{ panel: panel0 }, Cmd.map(Panel, panelCmd0)],
  update: (msg: Msg, model: Model) => {
    const [panel, cmd] = P.panel.update(msg.value, model.panel);
    return [{ panel }, Cmd.map(Panel, cmd)];
  },
  subscriptions: (model: Model) => Sub.map(Panel, P.panel.subscriptions(model.panel)),
});
