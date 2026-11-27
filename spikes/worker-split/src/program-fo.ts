// A parent embedding a child: one command with a reply (`random`), one subscription
// (`every`), and one command that never replies (`never`).
import { batch, none, tag, type Cmd, type Program, type Sub } from "./core-fo.ts";

export const LIMIT = 6;
type ChildMsg = { type: "Tick"; value: { time: number } } | { type: "Rolled"; value: number };
type ChildModel = { count: number; rolls: number[] };

const child = {
  init: (): [ChildModel, Cmd] => [{ count: 0, rolls: [] }, none],
  update(msg: ChildMsg, m: ChildModel): [ChildModel, Cmd] {
    switch (msg.type) {
      case "Tick": {
        const count = m.count + 1;
        return [{ ...m, count }, count % 2 === 0 ? tag("Rolled", { type: "random", max: 6 }) : none];
      }
      case "Rolled":
        return [{ ...m, rolls: [...m.rolls, msg.value] }, none];
    }
  },
  subscriptions: (m: ChildModel): Sub => (m.count < LIMIT ? tag("Tick", { type: "every", ms: 1 }) : none),
  view: (m: ChildModel) => `count=${m.count} rolls=${m.rolls.join(",")}`,
};

type Msg = { type: "Child"; value: ChildMsg } | { type: "Never"; value: unknown };
type Model = { child: ChildModel };

export const program: Program<Model, Msg, string> = {
  init() {
    const [c, cmd] = child.init();
    return [{ child: c }, batch(tag("Child", cmd), tag("Never", { type: "never" }))];
  },
  update(msg, m) {
    switch (msg.type) {
      case "Child": {
        const [c, cmd] = child.update(msg.value, m.child);
        return [{ child: c }, tag("Child", cmd)];
      }
      case "Never":
        return [m, none];
    }
  },
  subscriptions: (m) => tag("Child", child.subscriptions(m.child)),
  view: (m) => `child: ${child.view(m.child)}`,
};
