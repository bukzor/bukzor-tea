/** What a test of the core is written with: what a subscription's mealy machine gives. */

import type { Mealy, Subscription } from "./machine.ts";

/** What the mealy machine of `subscription` gives at `events`, from its first state. */
export function gives<Message>(
  subscription: Subscription<Message>,
  events: Iterable<unknown>,
): Message[] {
  let machine: Mealy<Message> = subscription;
  const given: Message[] = [];
  for (const event of events) {
    const [next, more] = machine.step(event);
    machine = next;
    given.push(...more);
  }
  return given;
}
