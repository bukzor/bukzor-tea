// Outer level: wraps the pair, so the counter sits two levels deep.
import { Cmd, Sub, program } from "./tea.ts";
import * as P from "./pair.ts";

export type Model = { readonly pair: P.Model };
export type Msg = { readonly type: "Pair"; readonly msg: P.Msg };

export const Pair = (msg: P.Msg): Msg => ({ type: "Pair", msg });

export const app = program({
  init: () => {
    const [pair, cmd] = P.pair.init();
    return [{ pair }, Cmd.map(Pair, cmd)];
  },
  update: (msg: Msg, model: Model) => {
    const [pair, cmd] = P.pair.update(msg.msg, model.pair);
    return [{ pair }, Cmd.map(Pair, cmd)];
  },
  subscriptions: (model: Model) => Sub.map(Pair, P.pair.subscriptions(model.pair)),
});
