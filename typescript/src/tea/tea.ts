/**
 * What a program is written with, re-exported: `import * as tea from
 * "./tea/tea.ts"`, then `tea.Machine`. Each name is defined in the module it
 * is exported from.
 *
 * Not here: a browser host's events (`./tea/browser.ts`), and what only a host,
 * or a test or a tool, uses: `./tea/hosting.ts` and `./tea/testing.ts`.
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
