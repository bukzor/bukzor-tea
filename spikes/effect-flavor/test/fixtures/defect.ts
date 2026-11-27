// Usage: node defect.ts <plain|surfacing>. Prints what a defect inside Effect.sync does.
import { Effect, Layer, ManagedRuntime } from "effect";
import * as silent from "../../src/effect.ts";
import * as surfacing from "../../src/effect-defects.ts";

const lib = process.argv[2] === "surfacing" ? surfacing : silent;
process.on("uncaughtException", (e) => console.log("UNCAUGHT", String(e)));
const h = lib.fromEffect(ManagedRuntime.make(Layer.empty), (_: "d") =>
  Effect.sync((): number => {
    throw new Error("boom");
  }),
);
h("d", (r) => console.log("REPLY", r));
setTimeout(() => console.log("DONE"), 20);
