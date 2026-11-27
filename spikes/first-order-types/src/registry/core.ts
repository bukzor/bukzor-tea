// Alternative to the phantom reply on the descriptor: adapters register each
// leaf's reply type by augmenting one core interface, keyed by `type`.
export interface Replies {}
export interface Cmd<M> {
  readonly __msg?: M;
}
export declare function cmd<D extends { type: keyof Replies }>(
  d: D,
): Cmd<Replies[D["type"]]>;
