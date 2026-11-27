// Elm-style core: a command/subscription leaf holds the function that turns
// its reply into a message, and `map` stores (f, inner) as a node rather than
// composing closures, so trees built from named functions compare equal.

export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;

export type Req = { readonly type: string };

/** Type-level only: pairs a request with the reply its interpreter produces. */
export interface Eff<Q extends Req = Req, R = unknown> {
  readonly req: Q;
  readonly reply: R;
}

type Node =
  | { readonly kind: "none" }
  | {
      readonly kind: "leaf";
      readonly req: Req;
      readonly toMsg: (reply: never) => unknown;
    }
  | { readonly kind: "batch"; readonly items: readonly Node[] }
  | {
      readonly kind: "map";
      readonly f: (msg: never) => unknown;
      readonly inner: Node;
    };

declare const cmdBrand: unique symbol;
declare const subBrand: unique symbol;
/** A command producing messages `M`, needing interpreters for effects `E`. */
export type Cmd<M, E extends Eff = never> = Node & {
  readonly [cmdBrand]?: readonly [M, E];
  readonly [subBrand]?: never;
};
/** A subscription producing messages `M`, needing sources for effects `E`. */
export type Sub<M, E extends Eff = never> = Node & {
  readonly [subBrand]?: readonly [M, E];
  readonly [cmdBrand]?: never;
};

type MsgOf<T> = T extends Cmd<infer M, Eff> | Sub<infer M, Eff> ? M : never;
type EffOf<T> = T extends Cmd<unknown, infer E> | Sub<unknown, infer E> ? E : never;

const NONE: Node = { kind: "none" };
const leaf = (req: Req, toMsg: (r: never) => unknown): Node => ({ kind: "leaf", req, toMsg });
const batchNode = (items: readonly Node[]): Node => ({ kind: "batch", items });
const mapNode = (f: (m: never) => unknown, inner: Node): Node => ({ kind: "map", f, inner });

export const Cmd = {
  none: NONE as Cmd<never>,
  of: <Q extends Req, R, M>(req: Q, toMsg: (reply: R) => M): Cmd<M, Eff<Q, R>> =>
    leaf(req, toMsg),
  batch: <const Cs extends readonly Cmd<unknown, Eff>[]>(
    ...cmds: Cs
  ): Cmd<MsgOf<Cs[number]>, EffOf<Cs[number]>> => batchNode(cmds),
  map: <A, M, E extends Eff>(f: (msg: A) => M, cmd: Cmd<A, E>): Cmd<M, E> =>
    mapNode(f, cmd),
};

export const Sub = {
  none: NONE as Sub<never>,
  of: <Q extends Req, R, M>(req: Q, toMsg: (reply: R) => M): Sub<M, Eff<Q, R>> =>
    leaf(req, toMsg),
  batch: <const Ss extends readonly Sub<unknown, Eff>[]>(
    ...subs: Ss
  ): Sub<MsgOf<Ss[number]>, EffOf<Ss[number]>> => batchNode(subs),
  map: <A, M, E extends Eff>(f: (msg: A) => M, sub: Sub<A, E>): Sub<M, E> =>
    mapNode(f, sub),
};

/** The handler set a command type requires (T2). */
export type Handlers<E extends Eff> = {
  readonly [X in E as X["req"]["type"]]: Handler<X["req"], X["reply"]>;
};
/** The source set a subscription type requires (T2). */
export type Sources<E extends Eff> = {
  readonly [X in E as X["req"]["type"]]: Source<X["req"], X["reply"]>;
};

export interface Program<Model, Msg, CE extends Eff, SE extends Eff> {
  readonly init: () => readonly [Model, Cmd<Msg, CE>];
  readonly update: (msg: Msg, model: Model) => readonly [Model, Cmd<Msg, CE>];
  readonly subscriptions: (model: Model) => Sub<Msg, SE>;
}

/** Identity helper: gives `update` a tuple contextual type so returns infer. */
export const program = <Model, Msg, CE extends Eff = never, SE extends Eff = never>(
  p: Program<Model, Msg, CE, SE>,
): Program<Model, Msg, CE, SE> => p;

/** Walk a tree to its leaves, composing each leaf's toMsg with the maps above it. */
const leaves = (node: Node, wrap: (m: unknown) => unknown, out: [Req, (r: unknown) => unknown][]) => {
  switch (node.kind) {
    case "none":
      return out;
    case "leaf": {
      const toMsg = node.toMsg as (r: unknown) => unknown;
      out.push([node.req, (r) => wrap(toMsg(r))]);
      return out;
    }
    case "batch":
      for (const item of node.items) leaves(item, wrap, out);
      return out;
    case "map": {
      const f = node.f as (m: unknown) => unknown;
      return leaves(node.inner, (m) => wrap(f(m)), out);
    }
  }
};

/** Subscription identity: structural equality of the request (no keys). */
const identity = (v: unknown): string =>
  JSON.stringify(v, (_k, x: unknown) =>
    x && typeof x === "object" && !Array.isArray(x)
      ? Object.fromEntries(Object.entries(x).sort(([a], [b]) => (a < b ? -1 : 1)))
      : x,
  );

/** Test interpreter: runs a command against synchronous fakes, returns the messages. */
export const simulate = <M, E extends Eff>(
  cmd: Cmd<M, E>,
  fakes: NoInfer<{ readonly [X in E as X["req"]["type"]]: (req: X["req"]) => X["reply"] }>,
): M[] => {
  const table = fakes as Record<string, (q: Req) => unknown>;
  return leaves(cmd, (m) => m, []).map(([q, toMsg]) => toMsg(table[q.type]!(q)) as M);
};

export interface RunOptions<Model, Msg, CE extends Eff, SE extends Eff> {
  readonly handlers: Handlers<CE>;
  readonly sources: Sources<SE>;
  readonly render?: (model: Model) => void;
  readonly observe?: (msg: Msg, before: Model, after: Model, cmd: Cmd<Msg, CE>) => void;
}

export const run = <Model, Msg, CE extends Eff, SE extends Eff>(
  p: Program<Model, Msg, CE, SE>,
  opts: RunOptions<Model, Msg, CE, SE>,
) => {
  const handlers = opts.handlers as Record<string, Handler<Req, unknown>>;
  const sources = opts.sources as Record<string, Source<Req, unknown>>;
  const queue: Msg[] = [];
  const inflight = new Set<Cancel>();
  type Live = { cancel: Cancel; toMsgs: ((r: unknown) => unknown)[] };
  let live = new Map<string, Live>();
  let draining = false;
  let stopped = false;
  let [model, initCmd] = p.init();

  const perform = (cmd: Node) => {
    for (const [q, toMsg] of leaves(cmd, (m) => m, [])) {
      let done = false;
      let cancel: Cancel | void = undefined;
      cancel = handlers[q.type]!(q, (r) => {
        if (done || stopped) return;
        done = true;
        if (cancel) inflight.delete(cancel);
        dispatch(toMsg(r) as Msg);
      });
      if (cancel && !done) inflight.add(cancel);
    }
  };

  const reconcile = () => {
    const next = new Map<string, Live>();
    for (const [q, toMsg] of leaves(p.subscriptions(model), (m) => m, [])) {
      const id = identity(q);
      const entry = next.get(id) ?? live.get(id) ?? { cancel: () => {}, toMsgs: [] };
      if (!next.has(id)) {
        entry.toMsgs = [];
        if (!live.has(id)) {
          entry.cancel = sources[q.type]!(q, (r) => {
            if (!stopped) for (const f of entry.toMsgs) dispatch(f(r) as Msg);
          });
        }
        next.set(id, entry);
      }
      entry.toMsgs.push(toMsg);
    }
    for (const [id, old] of live) if (!next.has(id)) old.cancel();
    live = next;
  };

  const drain = (start: () => void) => {
    draining = true;
    try {
      start();
      do {
        while (queue.length && !stopped) {
          const msg = queue.shift()!;
          const before = model;
          const [after, cmd] = p.update(msg, model);
          model = after;
          opts.observe?.(msg, before, after, cmd);
          perform(cmd);
        }
        if (!stopped) reconcile();
      } while (queue.length && !stopped);
      if (!stopped) opts.render?.(model);
    } finally {
      draining = false;
    }
  };

  const dispatch = (msg: Msg) => {
    if (stopped) return;
    queue.push(msg);
    if (!draining) drain(() => {});
  };

  const stop = () => {
    stopped = true;
    for (const c of inflight) c();
    for (const l of live.values()) l.cancel();
    inflight.clear();
    live.clear();
  };

  drain(() => perform(initCmd));
  return { dispatch, stop, model: () => model };
};
