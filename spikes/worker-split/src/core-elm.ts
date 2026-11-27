// Elm-style core: a command holds the function that builds its reply message; `map` composes it.
import type { Cancel, Handle, Handlers, Leaf, RunOptions, Sources } from "./types.ts";

export type Cmd<M> =
  | { kind: "none" }
  | { kind: "batch"; items: Cmd<M>[] }
  | { kind: "leaf"; cmd: Leaf; toMsg: (reply: never) => M };
/** Functions cannot be compared, so every subscription carries an explicit key (D2). */
export type Sub<M> =
  | { kind: "none" }
  | { kind: "batch"; items: Sub<M>[] }
  | { kind: "leaf"; key: string; sub: Leaf; toMsg: (reply: never) => M };

export const none = { kind: "none" } as const;
export const batch = <M>(...items: Cmd<M>[]): Cmd<M> => ({ kind: "batch", items });
export const cmd = <R, M>(c: Leaf, toMsg: (r: R) => M): Cmd<M> => ({ kind: "leaf", cmd: c, toMsg });
export const sub = <R, M>(key: string, s: Leaf, toMsg: (r: R) => M): Sub<M> => ({
  kind: "leaf",
  key,
  sub: s,
  toMsg,
});

export function mapCmd<A, B>(f: (a: A) => B, c: Cmd<A>): Cmd<B> {
  if (c.kind === "none") return c;
  if (c.kind === "batch") return { kind: "batch", items: c.items.map((i) => mapCmd(f, i)) };
  const g = c.toMsg as (r: unknown) => A;
  return { kind: "leaf", cmd: c.cmd, toMsg: (r: never) => f(g(r)) };
}

/** Keys must be unique across the whole tree, so mapping a child also prefixes its keys. */
export function mapSub<A, B>(prefix: string, f: (a: A) => B, s: Sub<A>): Sub<B> {
  if (s.kind === "none") return s;
  if (s.kind === "batch") return { kind: "batch", items: s.items.map((i) => mapSub(prefix, f, i)) };
  const g = s.toMsg as (r: unknown) => A;
  return { kind: "leaf", key: `${prefix}/${s.key}`, sub: s.sub, toMsg: (r: never) => f(g(r)) };
}

export type Program<Model, Msg, View> = {
  init: () => [Model, Cmd<Msg>];
  update: (msg: Msg, model: Model) => [Model, Cmd<Msg>];
  subscriptions: (model: Model) => Sub<Msg>;
  view?: (model: Model) => View;
};

type Fn<M> = (r: unknown) => M;

function leaves<T extends { kind: string }>(t: T, out: T[] = []): T[] {
  const n = t as unknown as { kind: string; items?: T[] };
  if (n.kind === "batch") for (const i of n.items!) leaves(i, out);
  else if (n.kind === "leaf") out.push(t);
  return out;
}

export function run<Model, Msg, View>(
  program: Program<Model, Msg, View>,
  handlers: Handlers,
  sources: Sources,
  opts: RunOptions<View> = {},
): Handle<Msg> {
  let [model, initCmd] = program.init();
  const queue: Msg[] = [];
  const inflight = new Set<{ cancel?: Cancel }>();
  const live = new Map<string, { stop: Cancel; toMsg: Fn<Msg> }>();
  let draining = false;
  let stopped = false;

  const perform = (c: Cmd<Msg>) => {
    for (const l of leaves(c)) {
      if (l.kind !== "leaf") continue;
      const toMsg = l.toMsg as Fn<Msg>;
      const entry: { cancel?: Cancel } = {};
      let done = false;
      inflight.add(entry);
      const cancel = handlers[l.cmd.type]!(l.cmd, (r: unknown) => {
        if (done || stopped) return;
        done = true;
        inflight.delete(entry);
        dispatch(toMsg(r));
      });
      if (done) continue;
      if (cancel) entry.cancel = cancel;
    }
  };

  const reconcile = () => {
    const want = new Map<string, { sub: Leaf; toMsg: Fn<Msg> }>();
    for (const l of leaves(program.subscriptions(model)))
      if (l.kind === "leaf") want.set(l.key, { sub: l.sub, toMsg: l.toMsg as Fn<Msg> });
    for (const [key, e] of live) if (!want.has(key)) (live.delete(key), e.stop());
    for (const [key, w] of want) {
      const existing = live.get(key);
      if (existing) {
        existing.toMsg = w.toMsg; // same key: keep the source, retarget its replies
        continue;
      }
      const entry = { stop: (() => {}) as Cancel, toMsg: w.toMsg };
      live.set(key, entry);
      entry.stop = sources[w.sub.type]!(w.sub, (r: unknown) => dispatch(entry.toMsg(r)));
    }
  };

  const dispatch = (msg: Msg) => {
    if (stopped) return;
    queue.push(msg);
    if (draining) return;
    draining = true;
    try {
      for (let m = queue.shift(); m !== undefined; m = queue.shift()) {
        const [next, c] = program.update(m, model);
        model = next;
        perform(c);
      }
    } finally {
      draining = false;
    }
    reconcile();
    if (program.view && opts.render) opts.render(program.view(model));
  };

  const stop = () => {
    stopped = true;
    for (const e of live.values()) e.stop();
    live.clear();
    for (const e of inflight) e.cancel?.();
    inflight.clear();
  };

  perform(initCmd);
  reconcile();
  if (program.view && opts.render) opts.render(program.view(model));
  return { dispatch, stop };
}
