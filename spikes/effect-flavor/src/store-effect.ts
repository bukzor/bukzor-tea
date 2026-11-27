import { Effect, Layer, ManagedRuntime } from "effect";
import type { Handler } from "./core-types.ts";
import { fromEffect } from "./effect.ts";
import { apply, type Backend, type StoreCmd, type StoreReply } from "./store-types.ts";

/** Effect flavor: the error channel must be `never`, so failure is caught into a reply. */
export const effectStore = (db: Backend): Handler<StoreCmd, StoreReply> =>
  fromEffect(ManagedRuntime.make(Layer.empty), (cmd: StoreCmd) =>
    Effect.try({
      try: () => apply(db, cmd),
      catch: (e): StoreReply => ({ ok: false, error: String(e) }),
    }).pipe(Effect.catch(Effect.succeed)),
  );
