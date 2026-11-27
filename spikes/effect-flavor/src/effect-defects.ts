// Variant of A.3 that surfaces defects (D3: "a throw is a defect and propagates").
// Same three signatures as effect.ts; only the private `fork` differs.
import { Cause, Effect, Exit, Fiber, type ManagedRuntime, Stream } from "effect";
import type { Handler, Source } from "./core-types.ts";

type Rt<R> = ManagedRuntime.ManagedRuntime<R, never>;

const fork = <R>(runtime: Rt<R>, eff: Effect.Effect<unknown, never, R>) => {
  const fiber = runtime.runFork(eff);
  fiber.addObserver((exit) => {
    if (Exit.isFailure(exit) && !Exit.hasInterrupts(exit)) {
      const defect = Cause.squash(exit.cause);
      queueMicrotask(() => {
        throw defect; // becomes an uncaught exception, like a throw in a plain handler
      });
    }
  });
  return () => void runtime.runFork(Fiber.interrupt(fiber));
};

export const fromEffect =
  <C, A, R>(
    runtime: Rt<R>,
    f: (cmd: C) => Effect.Effect<A, never, R>,
  ): Handler<C, A> =>
  (cmd, reply) =>
    fork(runtime, Effect.tap(f(cmd), (a) => Effect.sync(() => reply(a))));

export const fromStream =
  <S, A, R>(
    runtime: Rt<R>,
    f: (sub: S) => Stream.Stream<A, never, R>,
  ): Source<S, A> =>
  (sub, reply) =>
    fork(runtime, Stream.runForEach(f(sub), (a) => Effect.sync(() => reply(a))));
