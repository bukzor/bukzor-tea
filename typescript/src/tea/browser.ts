/**
 * The events a browser host offers: what a program may hold there. Another
 * arena (a terminal, a server) offers its own.
 */

/** A key's name, as the browser reports it: `" "`, `"r"`. */
export type Key = string;

/** A key went down. */
export class KeyDown {
  readonly key: Key;

  constructor(key: Key) {
    this.key = key;
  }
}

/** An animation frame: it is time to draw. */
export class Frame {}
