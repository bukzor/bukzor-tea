/**
 * The core, re-exported: what a tea machine is, and what running one means.
 * Pure: what the Lean formalizes and every binding ports. Each name is defined
 * in the module it is exported from.
 *
 * Exported as modules: `fixtures`, which tests above share; and `loop` and
 * `par`, whose classes a trace's vocabulary reads, as this facade's own cannot:
 * it names `Running`, as the canvas does.
 */

export * as fixtures from "./fixtures.ts";
export * as loop from "./loop.ts";
export * as par from "./par.ts";
export { Changes, Hold, Show } from "./changes.ts";
export { Time } from "./clock.ts";
export type { Instant } from "./clock.ts";
export { Output, step } from "./loop.ts";
export {
  AssertionError,
  Each,
  Placed,
  equal,
  isValue,
  key,
  refuseUnlessClassOfEvents,
  repr,
} from "./machine.ts";
export type {
  Class,
  Event,
  Give,
  Machine,
  Mealy,
  Next,
  Source,
  Subscription,
} from "./machine.ts";
export { InPlace, MachinePair, MachineParallel } from "./par.ts";
export type { Anywhere } from "./par.ts";
export { Run, Running, begin } from "./run.ts";
export { Sample, Sampled } from "./sampling.ts";
export { Started } from "./started.ts";
