// A.1 verbatim: the whole public surface an adapter targets.
export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;

/** Performs one command. May return a function that cancels it. */
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;

/** Runs one subscription until the returned function is called. */
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;
