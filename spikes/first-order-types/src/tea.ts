// First-order command and subscription types. Every value here is plain data;
// the type parameters ride on optional phantom properties that never exist at
// runtime, so values compare by deep equality.

declare const REPLY: unique symbol;
declare const MSG: unique symbol;
declare const LEAF: unique symbol;
declare const KIND: unique symbol;

/** A leaf command or subscription, as an adapter defines it. R is its reply. */
export interface Desc<R = unknown> {
  readonly type: string;
  readonly [REPLY]?: R;
}
export type ReplyOf<D> = D extends { readonly [REPLY]?: infer R } ? R : never;

/** A tree of leaves that, once interpreted, yields messages of type M. */
interface Node<Kind, M, L extends Desc> {
  readonly [KIND]?: Kind;
  readonly [MSG]?: M;
  readonly [LEAF]?: L;
}
export interface Cmd<M, L extends Desc> extends Node<"cmd", M, L> {}
export interface Sub<M, L extends Desc> extends Node<"sub", M, L> {}

type AnyNode = Node<unknown, unknown, Desc>;
type MsgOf<N> = N extends Node<unknown, infer M, Desc> ? M : never;
type LeafOf<N> = N extends Node<unknown, unknown, infer L> ? L : never;
type KindOf<N> = N extends Node<infer K, unknown, Desc> ? K : never;
type Rebuild<Kind, M, L extends Desc> = [Kind] extends ["sub"]
  ? Sub<M, L>
  : [Kind] extends ["cmd"]
    ? Cmd<M, L>
    : Node<Kind, M, L>;

// The phantoms make every node type "weak", so runtime values enter through
// this one unchecked cast.
const node = <N>(value: object): N => value as unknown as N;

// Runtime shapes. A leaf is the adapter's descriptor itself.
type Batch = { readonly $: "batch"; readonly of: readonly unknown[] };
type Tagged = {
  readonly $: "tag";
  readonly into: object;
  readonly of: unknown;
};

export const none = node<Cmd<never, never> & Sub<never, never>>({
  $: "batch",
  of: [],
} satisfies Batch);

export function cmd<D extends Desc>(d: D): Cmd<ReplyOf<D>, D> {
  return node(d);
}
export function sub<D extends Desc>(d: D): Sub<ReplyOf<D>, D> {
  return node(d);
}

export function batch<const Ns extends readonly AnyNode[]>(
  ...of: Ns
): Rebuild<KindOf<Ns[number]>, MsgOf<Ns[number]>, LeafOf<Ns[number]>> {
  return node({ $: "batch", of } satisfies Batch);
}

/**
 * Route each message as `{...into, value}`. `tag(k, n)` is `wrap({type: k}, n)`.
 * Wrapping `none` yields `none`, so a test can expect `none` at any depth.
 */
export function wrap<const T extends object, N extends AnyNode>(
  into: T,
  of: N,
): Rebuild<KindOf<N>, T & { value: MsgOf<N> }, LeafOf<N>> {
  return (of as unknown) === none
    ? node(none)
    : node({ $: "tag", into, of } satisfies Tagged);
}

export function tag<const K extends string, N extends AnyNode>(
  type: K,
  of: N,
): Rebuild<KindOf<N>, { type: K; value: MsgOf<N> }, LeafOf<N>> {
  return wrap({ type }, of) as never;
}

// Interpreters, as in SPEC Addendum A.1.
export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;

/** The handler set a program's leaf commands require, keyed by `type`. */
export type Handlers<L extends Desc> = {
  readonly [D in L as D["type"]]: Handler<D, ReplyOf<D>>;
};
export type Sources<L extends Desc> = {
  readonly [D in L as D["type"]]: Source<D, ReplyOf<D>>;
};

export interface Program<Model, Msg, CL extends Desc, SL extends Desc> {
  readonly init: readonly [Model, Cmd<Msg, CL>];
  readonly update: (msg: Msg, model: Model) => readonly [Model, Cmd<Msg, CL>];
  readonly subscriptions: (model: Model) => Sub<Msg, SL>;
}

/**
 * Fixes Model and Msg, infers the leaf sets from the bodies:
 * `program<Model, Msg>()({init, update, subscriptions})`.
 */
export const program =
  <Model, Msg>() =>
  <CL extends Desc = never, SL extends Desc = never>(
    p: Program<Model, Msg, CL, SL>,
  ): Program<Model, Msg, CL, SL> =>
    p;

export interface Handle<Msg> {
  dispatch(msg: Msg): void;
  stop(): void;
}

export declare function run<Model, Msg, CL extends Desc, SL extends Desc>(
  program: Program<Model, Msg, CL, SL>,
  interpreters: {
    readonly handlers: Handlers<CL>;
    readonly sources: Sources<SL>;
  },
): Handle<Msg>;
