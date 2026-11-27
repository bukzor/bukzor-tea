// The core with every front-runner at once: a route is a message constructor
// (data to the runtime), a leaf carries its reply type as a phantom,
// subscriptions are identified by request plus route, `dispatch` drains
// synchronously, handlers may return a cancel function, late replies are
// dropped, and any throw inside a drain stops the instance and is recorded.

// ---- types ----------------------------------------------------------------

export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;

declare const REPLY: unique symbol;
/** An adapter's leaf: its own plain request, with its reply type as a phantom. */
export interface Desc<R = unknown> {
  readonly type: string;
  readonly [REPLY]?: R;
}
export type ReplyOf<D> = D extends { readonly [REPLY]?: infer R } ? R : never;

declare const CTOR: unique symbol;
/** A message constructor made by `variant`: callable, and carries its template as data. */
export type Ctor<A, M> = ((value: A) => M) & {
  readonly into: object;
  readonly [CTOR]: true;
};
type Template<M> = M extends { readonly value: unknown } ? Omit<M, "value"> : never;
type ValueOf<M> = M extends { readonly value: infer V } ? V : never;

// Runtime shapes. A leaf is the adapter's request itself; `$` is reserved.
type Node =
  | Desc
  | { readonly $: "batch"; readonly of: readonly Node[] }
  | { readonly $: "map"; readonly into: object; readonly of: Node };

declare const CMD: unique symbol;
declare const SUB: unique symbol;
/** A command producing messages `M`, needing handlers for leaves `L`. */
export type Cmd<M, L extends Desc = never> = Node & {
  readonly [CMD]?: readonly [M, L];
  readonly [SUB]?: never;
};
/** A subscription producing messages `M`, needing sources for leaves `L`. */
export type Sub<M, L extends Desc = never> = Node & {
  readonly [SUB]?: readonly [M, L];
  readonly [CMD]?: never;
};
type MsgOf<T> = T extends Cmd<infer M, Desc> | Sub<infer M, Desc> ? M : never;
type LeafOf<T> = T extends Cmd<unknown, infer L> | Sub<unknown, infer L> ? L : never;

/** The handler set a command type requires (T2). */
export type Handlers<L extends Desc> = {
  readonly [D in L as D["type"]]: Handler<D, ReplyOf<D>>;
};
/** The source set a subscription type requires (T2). */
export type Sources<L extends Desc> = {
  readonly [D in L as D["type"]]: Source<D, ReplyOf<D>>;
};

export interface Program<Model, Msg, CL extends Desc = never, SL extends Desc = never> {
  readonly init: readonly [Model, Cmd<Msg, CL>];
  readonly update: (msg: Msg, model: Model) => readonly [Model, Cmd<Msg, CL>];
  readonly subscriptions: (model: Model) => Sub<Msg, SL>;
}

// ---- values ---------------------------------------------------------------

/** `variant<Msg>()({type: "Step"})` constructs Msg's `Step`; extra template fields (an id) are bound. */
export const variant =
  <M>() =>
  <const T extends Template<M>>(into: T): Ctor<ValueOf<Extract<M, T>>, M> =>
    Object.assign((value: unknown) => ({ ...into, value }), { into }) as never;

/** Lift an adapter's leaf to a command or subscription whose message is its reply. */
export const cmd = <D extends Desc>(leaf: D): Cmd<ReplyOf<D>, D> => leaf;
export const sub = <D extends Desc>(leaf: D): Sub<ReplyOf<D>, D> => leaf;

const NONE: Node = { $: "batch", of: [] };
const mapNode = (f: { readonly into: object }, of: Node): Node =>
  of === NONE ? NONE : { $: "map", into: f.into, of };

export const Cmd = {
  none: NONE as Cmd<never>,
  batch: <const Cs extends readonly Cmd<unknown, Desc>[]>(
    ...of: Cs
  ): Cmd<MsgOf<Cs[number]>, LeafOf<Cs[number]>> => ({ $: "batch", of }),
  map: <A, M, L extends Desc>(f: Ctor<A, M>, c: Cmd<A, L>): Cmd<M, L> => mapNode(f, c),
};
export const Sub = {
  none: NONE as Sub<never>,
  batch: <const Ss extends readonly Sub<unknown, Desc>[]>(
    ...of: Ss
  ): Sub<MsgOf<Ss[number]>, LeafOf<Ss[number]>> => ({ $: "batch", of }),
  map: <A, M, L extends Desc>(f: Ctor<A, M>, s: Sub<A, L>): Sub<M, L> => mapNode(f, s),
};

/** Identity helper: gives `update` a tuple contextual type so returns infer. */
export const program = <Model, Msg, CL extends Desc = never, SL extends Desc = never>(
  p: Program<Model, Msg, CL, SL>,
): Program<Model, Msg, CL, SL> => p;

// ---- runtime --------------------------------------------------------------

type Route = readonly object[];

/** Flatten a tree to its leaves, each with the templates above it, outermost first. */
const leaves = (n: Node, route: Route = [], out: [Desc, Route][] = []): [Desc, Route][] => {
  if (!("$" in n)) out.push([n, route]);
  else if (n.$ === "batch") for (const c of n.of) leaves(c, route, out);
  else leaves(n.of, [...route, n.into], out);
  return out;
};

/** The message a reply becomes: each template, innermost first, wraps the value. */
const deliver = (route: Route, reply: unknown): unknown =>
  route.reduceRight((value, into) => ({ ...into, value }), reply);

/** Subscription identity: structural equality of request and route, by sorted-key JSON. */
const identity = (v: unknown): string =>
  JSON.stringify(v, (_k, x: unknown) =>
    x && typeof x === "object" && !Array.isArray(x)
      ? Object.fromEntries(Object.entries(x).sort(([a], [b]) => (a < b ? -1 : 1)))
      : x,
  );

export interface RunOptions<Model, Msg, CL extends Desc, SL extends Desc> {
  readonly handlers: NoInfer<Handlers<CL>>;
  readonly sources: NoInfer<Sources<SL>>;
  readonly render?: (model: Model) => void;
  readonly observe?: (msg: Msg, before: Model, after: Model, cmd: Cmd<Msg, CL>) => void;
}

export interface Handle<Model, Msg> {
  /** Runs a drain before returning, unless one is running; then it only enqueues. */
  readonly dispatch: (msg: Msg) => void;
  readonly stop: () => void;
  readonly model: () => Model;
  /** The throw that stopped the instance, if one did. */
  readonly failure: () => { readonly error: unknown } | undefined;
}

export const run = <Model, Msg, CL extends Desc, SL extends Desc>(
  p: Program<Model, Msg, CL, SL>,
  opts: RunOptions<Model, Msg, CL, SL>,
): Handle<Model, Msg> => {
  const handlers = opts.handlers as unknown as Record<string, Handler<Desc, unknown>>;
  const sources = opts.sources as unknown as Record<string, Source<Desc, unknown>>;
  const queue: Msg[] = [];
  const inflight = new Set<Cancel>();
  const live = new Map<string, Cancel>();
  let model = p.init[0];
  let draining = false;
  let stopped = false;
  let failure: { readonly error: unknown } | undefined;

  const perform = (c: Node) => {
    for (const [leaf, route] of leaves(c)) {
      let done = false;
      let cancel: Cancel | void = undefined; // a synchronous reply runs before this is assigned
      cancel = handlers[leaf.type]!(leaf, (r) => {
        if (done) return; // a handler replies at most once
        done = true;
        if (cancel) inflight.delete(cancel);
        dispatch(deliver(route, r) as Msg);
      });
      // A handler that returns `void` may return any value at runtime; only a function cancels.
      if (typeof cancel === "function" && !done) inflight.add(cancel);
    }
  };

  const reconcile = () => {
    const want = new Map<string, [Desc, Route]>();
    for (const l of leaves(p.subscriptions(model))) want.set(identity(l), l);
    for (const [id, stopSource] of live) if (!want.has(id)) (live.delete(id), stopSource());
    for (const [id, [leaf, route]] of want) {
      if (live.has(id)) continue;
      let on = true; // a stopped source's late reply is dropped
      const stopSource = sources[leaf.type]!(leaf, (r) => on && dispatch(deliver(route, r) as Msg));
      live.set(id, () => ((on = false), stopSource()));
    }
  };

  const drain = (first?: () => void) => {
    draining = true;
    try {
      first?.();
      do {
        while (queue.length) {
          const msg = queue.shift()!;
          const before = model;
          const [after, c] = p.update(msg, model);
          model = after;
          opts.observe?.(msg, before, after, c);
          perform(c);
        }
        if (stopped) return;
        reconcile();
        if (!queue.length) opts.render?.(model);
      } while (queue.length);
    } catch (error) {
      // Fail-stop: whatever threw, the instance stops as `stop` does, and the error is kept.
      failure ??= { error };
      stop();
      throw error;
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
    if (stopped) return;
    stopped = true;
    queue.length = 0;
    for (const s of live.values()) s();
    for (const c of inflight) c();
    live.clear();
    inflight.clear();
  };

  drain(() => perform(p.init[1]));
  return { dispatch, stop, model: () => model, failure: () => failure };
};
