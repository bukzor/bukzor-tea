// The same program as program-fo.ts, Elm-style.
import { batch, cmd, mapCmd, mapSub, none, sub, type Cmd, type Program, type Sub } from "./core-elm.ts";

export const LIMIT = 6;
type ChildMsg = { type: "Tick"; value: { time: number } } | { type: "Rolled"; value: number };
type ChildModel = { count: number; rolls: number[] };

const child = {
  init: (): [ChildModel, Cmd<ChildMsg>] => [{ count: 0, rolls: [] }, none],
  update(msg: ChildMsg, m: ChildModel): [ChildModel, Cmd<ChildMsg>] {
    switch (msg.type) {
      case "Tick": {
        const count = m.count + 1;
        const roll = cmd({ type: "random", max: 6 }, (value: number): ChildMsg => ({ type: "Rolled", value }));
        return [{ ...m, count }, count % 2 === 0 ? roll : none];
      }
      case "Rolled":
        return [{ ...m, rolls: [...m.rolls, msg.value] }, none];
    }
  },
  subscriptions: (m: ChildModel): Sub<ChildMsg> =>
    m.count < LIMIT
      ? sub("tick", { type: "every", ms: 1 }, (value: { time: number }): ChildMsg => ({ type: "Tick", value }))
      : none,
  view: (m: ChildModel) => `count=${m.count} rolls=${m.rolls.join(",")}`,
};

type Msg = { type: "Child"; value: ChildMsg } | { type: "Never"; value: unknown };
type Model = { child: ChildModel };
const toParent = (value: ChildMsg): Msg => ({ type: "Child", value });

export const program: Program<Model, Msg, string> = {
  init() {
    const [c, cc] = child.init();
    const never = cmd({ type: "never" }, (value: unknown): Msg => ({ type: "Never", value }));
    return [{ child: c }, batch(mapCmd(toParent, cc), never)];
  },
  update(msg, m) {
    switch (msg.type) {
      case "Child": {
        const [c, cc] = child.update(msg.value, m.child);
        return [{ child: c }, mapCmd(toParent, cc)];
      }
      case "Never":
        return [m, none];
    }
  },
  subscriptions: (m) => mapSub("child", toParent, child.subscriptions(m.child)),
  view: (m) => `child: ${child.view(m.child)}`,
};
