// The first-order primitives this sketch builds on: leaf descriptors with a
// phantom reply type, `none`, `batch`, `wrap`, `tag`. Rewritten from the
// first-order spike's design (not imported), trimmed to what the sketch uses.

declare const REPLY: unique symbol;
declare const MSG: unique symbol;
declare const LEAF: unique symbol;
declare const KIND: unique symbol;

export interface Desc<R = unknown> {
  readonly type: string;
  readonly [REPLY]?: R;
}
export type ReplyOf<D> = D extends { readonly [REPLY]?: infer R } ? R : never;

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

const node = <N>(value: object): N => value as unknown as N;

export const none = node<Cmd<never, never> & Sub<never, never>>({
  $: "batch",
  of: [],
});

export const cmd = <D extends Desc>(d: D): Cmd<ReplyOf<D>, D> => node(d);
export const sub = <D extends Desc>(d: D): Sub<ReplyOf<D>, D> => node(d);

export function batch<const Ns extends readonly AnyNode[]>(
  ...of: Ns
): Rebuild<KindOf<Ns[number]>, MsgOf<Ns[number]>, LeafOf<Ns[number]>> {
  const kept = of.filter((n) => (n as unknown) !== none);
  return kept.length === 0 ? node(none)
    : kept.length === 1 ? node(kept[0] as object)
    : node({ $: "batch", of: kept });
}

export function wrap<const T extends object, N extends AnyNode>(
  into: T,
  of: N,
): Rebuild<KindOf<N>, T & { value: MsgOf<N> }, LeafOf<N>> {
  return (of as unknown) === none ? node(none) : node({ $: "tag", into, of });
}

export const tag = <const K extends string, N extends AnyNode>(type: K, of: N) =>
  wrap({ type }, of);

export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;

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
export type AnyProgram = Program<any, any, any, any>;
export type ModelOf<P> = P extends Program<infer M, any, any, any> ? M : never;
export type MessageOf<P> = P extends Program<any, infer M, any, any> ? M : never;
export type CmdLeafOf<P> = P extends Program<any, any, infer L, any> ? L : never;
export type SubLeafOf<P> = P extends Program<any, any, any, infer L> ? L : never;

export const program =
  <Model, Msg>() =>
  <CL extends Desc = never, SL extends Desc = never>(
    p: Program<Model, Msg, CL, SL>,
  ): Program<Model, Msg, CL, SL> =>
    p;

export declare function run<Model, Msg, CL extends Desc, SL extends Desc>(
  program: Program<Model, Msg, CL, SL>,
  interpreters: { readonly handlers: Handlers<CL>; readonly sources: Sources<SL> },
): { dispatch(msg: Msg): void; stop(): void };
