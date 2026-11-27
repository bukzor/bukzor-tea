// Middle level: two counters. Both subscribe to the same keydown request;
// the runtime shares one source and fans each key out to both.
import { Cmd, Sub, program } from "./tea.ts";
import * as C from "./counter.ts";

export type Model = { readonly left: C.Model; readonly right: C.Model };
export type Msg =
  | { readonly type: "Left"; readonly msg: C.Msg }
  | { readonly type: "Right"; readonly msg: C.Msg };

export const Left = (msg: C.Msg): Msg => ({ type: "Left", msg });
export const Right = (msg: C.Msg): Msg => ({ type: "Right", msg });

export const pair = program({
  init: () => {
    const [l, lc] = C.counter.init();
    const [r, rc] = C.counter.init();
    return [{ left: l, right: r }, Cmd.batch(Cmd.map(Left, lc), Cmd.map(Right, rc))];
  },
  update: (msg: Msg, model: Model) => {
    switch (msg.type) {
      case "Left": {
        const [left, cmd] = C.counter.update(msg.msg, model.left);
        return [{ ...model, left }, Cmd.map(Left, cmd)];
      }
      case "Right": {
        const [right, cmd] = C.counter.update(msg.msg, model.right);
        return [{ ...model, right }, Cmd.map(Right, cmd)];
      }
    }
  },
  subscriptions: (model: Model) =>
    Sub.batch(
      Sub.map(Left, C.counter.subscriptions(model.left)),
      Sub.map(Right, C.counter.subscriptions(model.right)),
    ),
});
