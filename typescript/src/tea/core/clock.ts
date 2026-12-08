/** The world's clock, a source like any other: its readings are its events. */

/** A point in time, in whole ms. A name, not a type: TypeScript has no `NewType` but by a cast. */
export type Instant = number;

/** A reading of the world's clock: `now`, the instant it reads. */
export class Time {
  readonly now: Instant;

  constructor(now: Instant) {
    this.now = now;
  }
}
