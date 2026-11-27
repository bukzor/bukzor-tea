// A list of counters, routed by id with `wrap`, so the parent's message keeps
// both the id and the child message without a nested envelope.
import { batch, none, program, wrap } from "./tea.ts";
import * as Counter from "./counter.ts";

export type Model = { readonly counters: readonly Counter.Model[] };
export type Msg = {
  readonly type: "Counter";
  readonly id: number;
  readonly value: Counter.Msg;
};

export const list = program<Model, Msg>()({
  init: [{ counters: [] }, none],
  update: (msg, model) => {
    const child = model.counters[msg.id];
    if (child === undefined) return [model, none];
    const [next, cmd] = Counter.counter.update(msg.value, child);
    const counters = model.counters.map((c, i) => (i === msg.id ? next : c));
    return [{ counters }, wrap({ type: "Counter", id: msg.id }, cmd)];
  },
  subscriptions: (model) =>
    batch(
      ...model.counters.map((c, id) =>
        wrap({ type: "Counter", id }, Counter.counter.subscriptions(c)),
      ),
    ),
});
