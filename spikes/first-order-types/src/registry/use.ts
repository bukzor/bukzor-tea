import type { Cmd } from "./core.ts";
import { randomInt } from "./random.ts";

export const ok: Cmd<number> = randomInt(1, 6);
// @ts-expect-error R1: the reply type came from the registry
export const bad: Cmd<string> = randomInt(1, 6);
