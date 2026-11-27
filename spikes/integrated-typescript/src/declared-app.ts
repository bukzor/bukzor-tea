// Acceptance program 1 with declared children: app > panel > counter, the same
// counter as the hand-routed version. No parent writes a route. Plus a keyed list.
import { byId, parent } from "./declared.ts";
import { Cmd } from "./tea.ts";
import { counter } from "./counter.ts";

type PanelMsg = { readonly type: "Reset" };
export const panel = parent<{}, PanelMsg>()({ Counter: counter })({
  init: [{}, Cmd.none],
  update: (_msg, model) => [{ ...model, children: { Counter: counter.init[0] } }, Cmd.none],
});

export const app = parent<{}>()({ Panel: panel })({ init: [{}, Cmd.none] });

// A keyed list: the own state lists the ids; the module starts and drops rows.
type ListOwn = { readonly next: number; readonly ids: readonly string[] };
type ListMsg = { readonly type: "Add" } | { readonly type: "Remove"; readonly id: string };
export const list = parent<ListOwn, ListMsg>()({ Row: byId(counter, (own) => own.ids) })({
  init: [{ next: 0, ids: [] }, Cmd.none],
  update: (msg, { own, children }) => {
    switch (msg.type) {
      case "Add":
        return [{ own: { next: own.next + 1, ids: [...own.ids, String(own.next)] }, children }, Cmd.none];
      case "Remove":
        return [{ own: { ...own, ids: own.ids.filter((id) => id !== msg.id) }, children }, Cmd.none];
    }
  },
});
