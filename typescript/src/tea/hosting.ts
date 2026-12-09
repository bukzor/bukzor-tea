/**
 * What a host of a program is written with, re-exported: `import * as hosting
 * from "./tea/hosting.ts"`, then `hosting.Host`. Each name is defined in the
 * module it is exported from.
 *
 * Beyond the Python's: `browsing`, a browser's world, which a page hands its
 * host.
 */

export { Hold, Running, Show } from "./core/core.ts";
export type { Event, Give } from "./core/core.ts";
export { Host, NOBODY, Performer, Read, SyncPerformer, browsing } from "./host/host.ts";
export type { Performs } from "./host/host.ts";
