/**
 * A reading and what it was taken at, `Sample`; the subscription to the latest
 * event of a source taken at each event of another, `Sampled`; and its mealy
 * machine.
 */

import { refuseUnlessClassOfEvents } from "./machine.ts";
import type { Class, Mealy, Source, Subscription } from "./machine.ts";

/**
 * `reading`, taken at `at`. `Sampled` gives the latest event of its source,
 * taken at an event; a part may be handed a reading taken at anything.
 */
export class Sample<Reading, At> {
  readonly reading: Reading;
  readonly at: At;

  constructor(reading: Reading, at: At) {
    this.reading = reading;
    this.at = at;
  }
}

/**
 * A subscription to the latest event of the class `source`, read at each
 * event of the class `at`: `new Sampled(Time, KeyDown)`, the time at each
 * key-down.
 *
 * Its mealy machine keeps each reading, as the latest; at any other event of
 * the class `at` it gives the latest reading, taken at that event; any other
 * event changes nothing. At its first state it has seen no reading, and gives
 * nothing.
 */
export class Sampled<Reading, At> implements Subscription<Sample<Reading, At>> {
  readonly source: Class<Reading>;
  readonly at: Class<At>;

  constructor(source: Class<Reading>, at: Class<At>) {
    refuseUnlessClassOfEvents(source);
    refuseUnlessClassOfEvents(at);
    this.source = source;
    this.at = at;
  }

  get sources(): readonly Source[] {
    return [this.source, this.at];
  }

  get samples(): readonly Source[] {
    return [this.source];
  }

  step(event: unknown): readonly [Mealy<Sample<Reading, At>>, readonly Sample<Reading, At>[]] {
    return event instanceof this.source ? [new Latest(this, event), []] : [this, []];
  }
}

/** The mealy machine of `sampled` once it has seen a reading: `reading`, the latest. */
class Latest<Reading, At> implements Mealy<Sample<Reading, At>> {
  readonly sampled: Sampled<Reading, At>;
  readonly reading: Reading;

  constructor(sampled: Sampled<Reading, At>, reading: Reading) {
    this.sampled = sampled;
    this.reading = reading;
  }

  step(event: unknown): readonly [Latest<Reading, At>, readonly Sample<Reading, At>[]] {
    if (event instanceof this.sampled.source) {
      return [new Latest(this.sampled, event), []];
    } else if (event instanceof this.sampled.at) {
      return [this, [new Sample(this.reading, event)]];
    } else {
      return [this, []];
    }
  }
}
