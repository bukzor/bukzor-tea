/**
 * The host, re-exported: a pump of a program's run and the modules that
 * perform what it causes. Effectful, and checked by no trace. Each name is
 * defined in the module it is exported from.
 *
 * Exported as a module: `testing`, what a test of a host is written with.
 */

export * as testing from "./testing.ts";
export { Failed } from "./pump.ts";
export { Host, NOBODY, Performer, Performers, Read, SyncPerformer } from "./hosting.ts";
export type { Performs, PerformsAndReads } from "./hosting.ts";
