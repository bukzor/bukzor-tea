/**
 * What a host is asked to do when what a program holds or shows changes,
 * `Hold` and `Show`; and `Changes`, the mealy machine that gives them. It is
 * for a program's outputs what `Sampled` is for its inputs: `Sampled` makes
 * messages of the events a host gives, and `Changes` makes causes of what a
 * program gives.
 */

import type { Output } from "./loop.ts";
import { equal, sourcesOf } from "./machine.ts";
import type { Source } from "./machine.ts";

/**
 * That `sources` run: those the subscriptions the program holds name. The
 * others may stop, as no subscription held could tell their events were left
 * out. They are every class held, whatever gives it, `Started` and the results
 * of causes among them; so a source's module looks among them for each class
 * its events are of, its own or one above it.
 */
export class Hold {
  readonly sources: readonly Source[];

  constructor(sources: readonly Source[]) {
    this.sources = sources;
  }
}

/** That `view` be shown. */
export class Show<View> {
  readonly view: View;

  constructor(view: View) {
    this.view = view;
  }
}

/**
 * A mealy machine over a program's outputs, at the last one's `Hold` and
 * `Show`, if it has been given one. At each output it gives `Hold` of the
 * sources its subscriptions name, unless they are, as a set, those `held`; and
 * `Show` of its view, unless it is the one `shown`.
 */
export class Changes<View> {
  readonly held: Hold | null;
  readonly shown: Show<View> | null;

  constructor(held: Hold | null = null, shown: Show<View> | null = null) {
    this.held = held;
    this.shown = shown;
  }

  step<Message, Caused>(
    output: Output<Message, View, Caused>,
  ): readonly [Changes<View>, readonly (Hold | Show<View>)[]] {
    const hold = new Hold(sourcesOf(output.subscriptions));
    const show = new Show(output.view);
    const held =
      this.held !== null &&
      this.held.sources.length === hold.sources.length &&
      hold.sources.every((source) => this.held?.sources.includes(source));
    const shown = this.shown !== null && equal(show, this.shown);
    return [new Changes(hold, show), [...(held ? [] : [hold]), ...(shown ? [] : [show])]];
  }
}
