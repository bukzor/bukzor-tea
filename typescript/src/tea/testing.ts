/**
 * What a test or a tool of a program is written with: `import * as testing
 * from "./tea/testing.ts"`, then `testing.run`. Re-exported, each name from the
 * module that defines it; and the vocabulary a trace is read in, defined here.
 *
 * Beyond the Python's: `equal`, the core's equality of values, which the
 * Python writes `==`.
 */

import * as fixtures from "./core/fixtures.ts";
import { loop, par } from "./core/core.ts";
import * as record from "./record/record.ts";
import * as tea from "./tea.ts";

export { InPlace, Output, Run, Running, equal, key, step } from "./core/core.ts";
export type { Anywhere, Mealy } from "./core/core.ts";
export { HeldAgain, HeldAgainWithinAnEvent, Poke, Position, Tick } from "./core/fixtures.ts";
export { World, play, run } from "./host/testing.ts";
export type { Script } from "./host/testing.ts";
export {
  Divergence,
  Held,
  Showed,
  Updated,
  Vocabulary,
  asJson,
  fromJson,
  monitoring,
  replay,
} from "./record/record.ts";
export type { Record } from "./record/record.ts";
export { records } from "./record/testing.ts";

/**
 * What a trace of a program of `modules` may hold: their classes, and those of
 * tea's own that a run writes (`tea.Each`, a run's `Output`, a subscription
 * `InPlace`). Two different classes of one name are an error.
 */
export function vocabulary(...modules: readonly object[]): record.Vocabulary {
  return record.vocabulary(...modules, tea, par, loop);
}

/** What a trace of a machine of tea's fixtures may hold (`HeldAgain`). */
export const FIXTURES_KNOWN = vocabulary(fixtures);
