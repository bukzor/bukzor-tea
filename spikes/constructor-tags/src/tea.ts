// Constructor tags: the only mapper a command or subscription accepts is a
// message constructor made by `variant`. To the types it is a function
// `(value: A) => M`, so `map` keeps Elm-style's non-recursive types. To the
// runtime it is its template object `into`, so a command tree is plain data:
// `map(ctor, inner)` stores `{$: "map", into, of}` and never the function.

// ---- types ----------------------------------------------------------------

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

declare const ctorBrand: unique symbol;
/** A message constructor: callable, and carries its template as data. */
export type Ctor<A, M> = ((value: A) => M) & {
  readonly into: object;
  readonly [ctorBrand]: true;
};

/** The data part of each variant of M that has a `value` field. */
type Template<M> = M extends { readonly value: unknown } ? Omit<M, "value"> : never;
type ValueOf<M> = M extends { readonly value: infer V } ? V : never;

declare const cmdBrand: unique symbol;
declare const subBrand: unique symbol;
// Runtime shapes. A leaf is the adapter's request itself.
type Node =
  | Req
  | { readonly $: "batch"; readonly of: readonly Node[] }
  | { readonly $: "map"; readonly into: object; readonly of: Node };

/** A command producing messages `M`, needing handlers for effects `E`. */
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

/** The handler set a command type requires (T2). */
export type Handlers<E extends Eff> = {
  readonly [X in E as X["req"]["type"]]: Handler<X["req"], X["reply"]>;
};
/** The source set a subscription type requires (T2). */
export type Sources<E extends Eff> = {
  readonly [X in E as X["req"]["type"]]: Source<X["req"], X["reply"]>;
};

export interface Program<Model, Msg, CE extends Eff, SE extends Eff> {
  readonly init: readonly [Model, Cmd<Msg, CE>];
  readonly update: (msg: Msg, model: Model) => readonly [Model, Cmd<Msg, CE>];
  readonly subscriptions: (model: Model) => Sub<Msg, SE>;
}

// ---- values ---------------------------------------------------------------

/**
 * `variant<Msg>()({type: "Step"})` is the constructor of Msg's `Step` variant.
 * Any extra fields of the template (an id) are bound into every message.
 */
export const variant =
  <M>() =>
  <const T extends Template<M>>(into: T): Ctor<ValueOf<Extract<M, T>>, M> =>
    Object.assign((value: unknown) => ({ ...into, value }), { into }) as never;

const NONE: Node = { $: "batch", of: [] };
const mapNode = (f: { into: object }, of: Node): Node =>
  of === NONE ? NONE : { $: "map", into: f.into, of };

export const Cmd = {
  none: NONE as Cmd<never>,
  of: <Q extends Req, R>(req: Q): Cmd<R, Eff<Q, R>> => req,
  batch: <const Cs extends readonly Cmd<unknown, Eff>[]>(
    ...of: Cs
  ): Cmd<MsgOf<Cs[number]>, EffOf<Cs[number]>> => ({ $: "batch", of }),
  map: <A, M, E extends Eff>(f: Ctor<A, M>, cmd: Cmd<A, E>): Cmd<M, E> => mapNode(f, cmd),
};

export const Sub = {
  none: NONE as Sub<never>,
  of: <Q extends Req, R>(req: Q): Sub<R, Eff<Q, R>> => req,
  batch: <const Ss extends readonly Sub<unknown, Eff>[]>(
    ...of: Ss
  ): Sub<MsgOf<Ss[number]>, EffOf<Ss[number]>> => ({ $: "batch", of }),
  map: <A, M, E extends Eff>(f: Ctor<A, M>, sub: Sub<A, E>): Sub<M, E> => mapNode(f, sub),
};

/** Identity helper: gives `update` a tuple contextual type so returns infer. */
export const program = <Model, Msg, CE extends Eff = never, SE extends Eff = never>(
  p: Program<Model, Msg, CE, SE>,
): Program<Model, Msg, CE, SE> => p;

// ---- runtime --------------------------------------------------------------

type Route = readonly object[];

/** Flatten a tree to its leaves, each with the templates above it, outermost first. */
const leaves = (n: Node, route: Route = [], out: [Req, Route][] = []): [Req, Route][] => {
  if (!("$" in n)) out.push([n, route]);
  else if (n.$ === "batch") for (const c of n.of) leaves(c, route, out);
  else leaves(n.of, [...route, n.into], out);
  return out;
};

/** Build the message a reply becomes: each template, innermost first, wraps the value. */
const deliver = (route: Route, reply: unknown): unknown =>
  route.reduceRight((value, into) => ({ ...into, value }), reply);

/** Subscription identity: structural equality of request and route (no keys). */
const identity = (v: unknown): string =>
  JSON.stringify(v, (_k, x: unknown) =>
    x && typeof x === "object" && !Array.isArray(x)
      ? Object.fromEntries(Object.entries(x).sort(([a], [b]) => (a < b ? -1 : 1)))
      : x,
  );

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
  let live = new Map<string, Cancel>();
  let draining = false;
  let stopped = false;
  let [model, initCmd] = p.init;

  const perform = (cmd: Cmd<Msg, CE>) => {
    for (const [req, route] of leaves(cmd as Node)) {
      let done = false;
      let cancel: Cancel | void = undefined;
      cancel = handlers[req.type]!(req, (r) => {
        if (done || stopped) return;
        done = true;
        if (cancel) inflight.delete(cancel);
        dispatch(deliver(route, r) as Msg);
      });
      if (cancel && !done) inflight.add(cancel);
    }
  };

  const reconcile = () => {
    const next = new Map<string, Cancel>();
    for (const [req, route] of leaves(p.subscriptions(model) as Node)) {
      const id = identity([req, route]);
      if (next.has(id)) continue;
      const cancel =
        live.get(id) ??
        sources[req.type]!(req, (r) => {
          if (!stopped) dispatch(deliver(route, r) as Msg);
        });
      next.set(id, cancel);
    }
    for (const [id, cancel] of live) if (!next.has(id)) cancel();
    live = next;
  };

  const drain = () => {
    draining = true;
    try {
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
    if (!draining) drain();
  };

  const stop = () => {
    stopped = true;
    for (const c of inflight) c();
    for (const c of live.values()) c();
    inflight.clear();
    live.clear();
  };

  draining = true;
  perform(initCmd);
  drain();
  return { dispatch, stop, model: () => model };
};
