/** A host module that several tests share: the doubler. */

import { Double, Doubled } from "../core/fixtures.ts";
import type { Give } from "../core/core.ts";
import { Performer } from "./hosting.ts";

export function doubles(caused: Double, give: Give): void {
  give(new Doubled(caused.n, 2 * caused.n));
}

/** The host module that doubles. */
export const DOUBLER = new Performer(Double, doubles);
