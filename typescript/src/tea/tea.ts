/**
 * What a program is written with, re-exported: `import * as tea from
 * "./tea/tea.ts"`, then `tea.Machine`. Each name is defined in the module it
 * is exported from.
 *
 * Not here: a browser host's events, and what only a host, a test or a tool
 * uses, which each imports from the facade of the layer that defines it.
 */

export {
  Each,
  MachinePair,
  MachineParallel,
  Placed,
  Sample,
  Sampled,
  Started,
  Time,
} from "./core/core.ts";
export type { Instant, Machine, Next, Subscription } from "./core/core.ts";
export { Parent } from "./derived/derived.ts";
export { Monitor } from "./record/record.ts";
