// Addendum A.1, verbatim: the only surface handlers, sources and the split adapter see.
export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;

/** A leaf command or subscription: data, routed by `type`. */
export type Leaf = { readonly type: string; readonly [field: string]: unknown };

// Interpreter sets are loosely typed on purpose: T2 belongs to other spikes.
export type Handlers = Record<string, Handler<any, any>>;
export type Sources = Record<string, Source<any, any>>;

export type RunOptions<V> = { render?: (view: V) => void };
export type Handle<M> = { dispatch: (msg: M) => void; stop: () => void };
