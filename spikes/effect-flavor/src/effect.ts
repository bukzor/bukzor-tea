// A.3 with the fewest changes. v3 -> v4 change: Effect.async is Effect.callback.
import { Effect, Fiber, type ManagedRuntime, Stream } from "effect";
import type { Handler, Source } from "./core-types.ts";

export const fromEffect =
  <C, A, R>(
    runtime: ManagedRuntime.ManagedRuntime<R, never>,
    f: (cmd: C) => Effect.Effect<A, never, R>,
  ): Handler<C, A> =>
  (cmd, reply) => {
    const fiber = runtime.runFork(
      Effect.tap(f(cmd), (a) => Effect.sync(() => reply(a))),
    );
    return () => void runtime.runFork(Fiber.interrupt(fiber));
  };

export const fromStream =
  <S, A, R>(
    runtime: ManagedRuntime.ManagedRuntime<R, never>,
    f: (sub: S) => Stream.Stream<A, never, R>,
  ): Source<S, A> =>
  (sub, reply) => {
    const fiber = runtime.runFork(
      Stream.runForEach(f(sub), (a) => Effect.sync(() => reply(a))),
    );
    return () => void runtime.runFork(Fiber.interrupt(fiber));
  };

export const toEffect =
  <C, A>(handler: Handler<C, A>) =>
  (cmd: C): Effect.Effect<A> =>
    Effect.callback<A>((resume) => {
      const cancel = handler(cmd, (a) => resume(Effect.succeed(a)));
      return cancel ? Effect.sync(cancel) : undefined;
    });
