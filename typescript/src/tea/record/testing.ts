/**
 * What a test of the record is written with: what monitors record of a program
 * stepped by hand.
 */

import { step } from "../core/core.ts";
import type { Machine } from "../core/core.ts";
import { monitoring } from "./monitor.ts";
import type { Record } from "./monitor.ts";

/**
 * What the monitors named `names` record while `program` begins, and is given
 * `messages`.
 */
export function records<State, Message, View, Caused>(
  program: Machine<State, Message, View, Caused>,
  messages: Iterable<Message>,
  ...names: readonly string[]
): Record[] {
  const records: Record[] = [];
  monitoring(names, (record) => records.push(record), () => {
    let state = program.init();
    for (const message of messages) [state] = step(program, state, message);
  });
  return records;
}
