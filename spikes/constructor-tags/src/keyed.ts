// A list of counters. Each child's constructor binds its id into the
// template, so the route is still plain data.
import { Cmd, Sub, program, variant } from "./tea.ts";
import * as C from "./counter.ts";

export type Model = { readonly counters: readonly C.Model[] };
export type Msg = { readonly type: "Counter"; readonly id: number; readonly value: C.Msg };

export const CounterAt = (id: number) => variant<Msg>()({ type: "Counter", id });

export const list = program({
  init: [{ counters: [C.counter.init[0], C.counter.init[0]] }, Cmd.none],
  update: (msg: Msg, model: Model) => {
    const child = model.counters[msg.id];
    if (child === undefined) return [model, Cmd.none];
    const [next, cmd] = C.counter.update(msg.value, child);
    const counters = model.counters.map((c, i) => (i === msg.id ? next : c));
    return [{ counters }, Cmd.map(CounterAt(msg.id), cmd)];
  },
  subscriptions: (model: Model) =>
    Sub.batch(...model.counters.map((c, id) => Sub.map(CounterAt(id), C.counter.subscriptions(c)))),
});
