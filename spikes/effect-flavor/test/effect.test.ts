import assert from "node:assert/strict";
import { test } from "node:test";
import { Effect, Layer, ManagedRuntime, Stream } from "effect";
import type { Handler } from "../src/core-types.ts";
import { fromEffect, fromStream, toEffect } from "../src/effect.ts";

const runtime = ManagedRuntime.make(Layer.empty);
const tick = () => new Promise<void>((r) => setTimeout(r, 5));

test("fromEffect: cancel interrupts the fiber and runs finalizers (asynchronously)", async () => {
  const log: string[] = [];
  const h = fromEffect(runtime, (_: "go") =>
    Effect.never.pipe(
      Effect.ensuring(Effect.sync(() => log.push("finalized"))),
      Effect.as("unreachable"),
    ),
  );
  const replies: string[] = [];
  const cancel = h("go", (r) => replies.push(r));
  assert.equal(typeof cancel, "function");
  await tick();
  cancel?.();
  const syncLog = [...log];
  await tick();
  assert.deepEqual(log, ["finalized"]);
  assert.deepEqual(replies, []);
  console.log("finalizer ran synchronously inside cancel():", syncLog.length > 0);
});

test("fromStream: cancel interrupts the fiber and runs finalizers", async () => {
  const log: string[] = [];
  const src = fromStream(runtime, (_: "s") =>
    Stream.make(1, 2).pipe(
      Stream.concat(Stream.never),
      Stream.ensuring(Effect.sync(() => log.push("finalized"))),
    ),
  );
  const replies: number[] = [];
  const cancel = src("s", (r) => replies.push(r));
  await tick();
  assert.deepEqual(replies, [1, 2]);
  cancel?.();
  await tick();
  assert.deepEqual(log, ["finalized"]);
});

test("toEffect: interrupting the Effect calls the plain handler's cancel", async () => {
  let cancelled = 0;
  const plain: Handler<"x", number> = () => () => void cancelled++;
  const fiber = runtime.runFork(toEffect(plain)("x"));
  await tick();
  assert.equal(cancelled, 0);
  fiber.interruptUnsafe();
  await tick();
  assert.equal(cancelled, 1);
});

test("toEffect: reply resolves the Effect; cancel is not called", async () => {
  let cancelled = 0;
  const plain: Handler<"x", number> = (_, reply) => {
    setTimeout(() => reply(7), 1);
    return () => void cancelled++;
  };
  assert.equal(await runtime.runPromise(toEffect(plain)("x")), 7);
  assert.equal(cancelled, 0);
});

test("defect: a throw inside Effect.sync never reaches reply", async () => {
  const errs: unknown[] = [];
  const orig = console.error;
  console.error = (...a) => void errs.push(a);
  try {
    const replies: unknown[] = [];
    const h = fromEffect(runtime, (_: "d") =>
      Effect.sync((): number => {
        throw new Error("boom");
      }),
    );
    h("d", (r) => replies.push(r));
    await tick();
    assert.deepEqual(replies, []);
  } finally {
    console.error = orig;
  }
  console.log("console.error calls for defect:", errs.length, String(errs[0]).slice(0, 120));
});

test("reply after cancel: effect already resolved but fiber not yet interrupted", async () => {
  let resolve!: (n: number) => void;
  const p = new Promise<number>((r) => (resolve = r));
  const replies: number[] = [];
  const h = fromEffect(runtime, (_: "x") => Effect.promise(() => p));
  const cancel = h("x", (r) => replies.push(r));
  await tick();
  resolve(1); // settle the promise ...
  cancel?.(); // ... and cancel in the same tick, before the fiber resumes
  await tick();
  console.log("replies after same-tick resolve+cancel:", replies);
});

test("reply after cancel: fully synchronous effect replies inside the handler call", () => {
  const replies: number[] = [];
  const h = fromEffect(runtime, (_: "x") => Effect.succeed(1));
  h("x", (r) => replies.push(r));
  console.log("sync effect replied before handler returned:", replies);
});

test("reply after cancel: source stream resolved then cancelled in the same tick", async () => {
  let resolve!: (n: number) => void;
  const p = new Promise<number>((r) => (resolve = r));
  const replies: number[] = [];
  const src = fromStream(runtime, (_: "s") => Stream.fromEffect(Effect.promise(() => p)));
  const cancel = src("s", (r) => replies.push(r));
  await tick();
  resolve(1);
  cancel?.();
  await tick();
  console.log("stream replies after same-tick resolve+cancel:", replies);
});

test("reply after cancel: a reply that cancels its own source stops further replies", async () => {
  const replies: number[] = [];
  let cancel: (() => void) | undefined;
  const src = fromStream(runtime, (_: "s") =>
    Stream.make(1, 2, 3).pipe(Stream.mapEffect((n) => Effect.sleep(2).pipe(Effect.as(n)))),
  );
  cancel = src("s", (r) => {
    replies.push(r);
    cancel?.(); // asynchronous stream: cancel is defined by the first reply
  });
  await new Promise((r) => setTimeout(r, 30));
  assert.deepEqual(replies, [1]);
});

test("a source that replies synchronously does so before the core holds its Cancel", () => {
  const replies: number[] = [];
  let cancel: (() => void) | undefined;
  const src = fromStream(runtime, (_: "s") => Stream.make(1, 2, 3));
  cancel = src("s", (r) => {
    replies.push(r);
    cancel?.(); // still undefined: src() has not returned yet
  });
  assert.deepEqual(replies, [1, 2, 3]);
});

test("reply after cancel: plain handler that ignores cancel still replies (core must guard)", async () => {
  const replies: number[] = [];
  const plain: Handler<"x", number> = (_, reply) => void setTimeout(() => reply(1), 1);
  // Lifted into Effect, interrupted before it replies: Effect drops the late reply.
  const fiber = runtime.runFork(toEffect(plain)("x").pipe(Effect.tap((n) => Effect.sync(() => replies.push(n)))));
  fiber.interruptUnsafe();
  await tick();
  assert.deepEqual(replies, []);
  // Called directly it replies regardless: nothing in the plain signature prevents it.
  const direct: number[] = [];
  const cancel = plain("x", (n) => direct.push(n));
  assert.equal(cancel, undefined);
  await tick();
  assert.deepEqual(direct, [1]);
});

test("round trip: fromEffect(toEffect(plain)) preserves reply and cancel", async () => {
  let cancelled = 0;
  const plain: Handler<"x", number> = (_, reply) => {
    const t = setTimeout(() => reply(42), 10);
    return () => {
      cancelled++;
      clearTimeout(t);
    };
  };
  const round = fromEffect(runtime, toEffect(plain));
  const replies: number[] = [];
  round("x", (n) => replies.push(n));
  await new Promise((r) => setTimeout(r, 30));
  assert.deepEqual(replies, [42]);
  assert.equal(cancelled, 0);

  const replies2: number[] = [];
  const cancel = round("x", (n) => replies2.push(n));
  await tick();
  cancel?.();
  await new Promise((r) => setTimeout(r, 30));
  assert.equal(cancelled, 1);
  assert.deepEqual(replies2, []);
});

test("D3 compile-time: a failable effect does not type-check", () => {
  // @ts-expect-error -- error type must be `never`
  fromEffect(runtime, (_: "x") => Effect.fail("nope"));
  // @ts-expect-error -- a Promise-rejecting effect has error type UnknownError
  fromEffect(runtime, (_: "x") => Effect.tryPromise(() => Promise.resolve(1)));
  // @ts-expect-error -- v3 name, gone in v4
  Effect.async;
});
