/**
 * A trace: a monitor's records, each written as a line of JSON and read back;
 * and replaying one, which runs a machine through the records and checks it.
 */

import { AssertionError } from "../core/core.ts";
import type { Machine } from "../core/core.ts";
import { Began, Held, Showed, Updated } from "./monitor.ts";
import type { Record } from "./monitor.ts";
import { Vocabulary, build, dumps, encode, same } from "./wire.ts";

/** Each class of record, by its bare name. */
const RECORDS = new Vocabulary({ Began, Updated, Showed, Held });

/** `record`, as one line of JSON: as the wire writes any class's instance. */
export function asJson(record: Record): string {
  return dumps(encode(record));
}

/** The record `line` writes; the values it holds are built of `known` classes only. */
export function fromJson(line: string, known: Vocabulary): Record {
  const data: unknown = JSON.parse(line);
  const [kind, fields] =
    typeof data === "object" && data !== null ? (Object.entries(data)[0] ?? []) : [];
  const record = kind === undefined ? undefined : RECORDS.classes.get(kind);
  if (record === undefined || typeof fields !== "object" || fields === null) {
    throw new AssertionError(line);
  }
  const built = build(record, fields, known);
  if (!(built instanceof Began || built instanceof Updated || built instanceof Showed || built instanceof Held)) {
    throw new AssertionError(line);
  }
  return built;
}

/** A record a machine does not reproduce, and the result it gave instead. */
export class Divergence {
  readonly record: Record;
  readonly result: unknown;

  constructor(record: Record, result: unknown) {
    this.record = record;
    this.result = result;
  }
}

/**
 * Each of `records` that `machine` does not reproduce.
 *
 * The records are a run, and `machine` is run through them: begun at each
 * `Began`, and given each `Updated`'s message at the state it has reached.
 * Each record is checked at that state: what it caused, showed or held. The
 * state is the machine's own, never a record's.
 *
 * A divergence changes no state, so every record is checked. Past the first,
 * the records may hold what this machine would not have been given (the
 * result of a cause it did not cause), so later divergences may follow from
 * the first.
 *
 * A trace's messages are not typed as `machine`'s, so `update` is handed them
 * unchecked: `machine` is any machine, whose methods' parameters the checker
 * takes as bivariant. The records are of one monitor, as asserted: a sink may
 * take several monitors' (`monitoring`), and their calls interleaved are no
 * one machine's run.
 */
export function* replay(
  machine: Machine<unknown, unknown, unknown, unknown>,
  records: Iterable<Record>,
): Generator<Divergence> {
  let state = machine.init();
  const monitors = new Set<string>();
  for (const record of records) {
    monitors.add(record.monitor);
    if (monitors.size !== 1) {
      throw new AssertionError(
        `records of the monitors ${JSON.stringify([...monitors].sort())}: replay each one's apart`,
      );
    }
    let result: unknown;
    let recorded: unknown;
    if (record instanceof Began) {
      state = machine.init();
      continue;
    } else if (record instanceof Updated) {
      [state, result] = machine.update(state, record.message);
      recorded = record.caused;
    } else if (record instanceof Showed) {
      result = machine.view(state);
      recorded = record.view;
    } else {
      result = machine.subscriptions(state);
      recorded = record.subscriptions;
    }
    if (!same(result, recorded)) yield new Divergence(record, result);
  }
}
