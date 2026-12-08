/**
 * The record, re-exported: a monitor's records, written as a trace and read
 * back, and replayed against a machine. What a binding implements, beside the
 * core, to be checked by the traces under `spec/`. Each name is defined in the
 * module it is exported from.
 *
 * Exported as a module: `testing`, what a test of a record is written with.
 */

export * as testing from "./testing.ts";
export { Held, Monitor, Showed, Updated, monitoring } from "./monitor.ts";
export type { Record } from "./monitor.ts";
export { Divergence, asJson, fromJson, replay } from "./trace.ts";
export { Vocabulary, vocabulary } from "./wire.ts";
