/**
 * The asker, as `spec/ask/README.md` states it: it asks its host to double each
 * number it is given, and totals the doublings. Its state is the total.
 */

import * as tea from "./tea/tea.ts";

/** Someone asks that `n` be doubled, and added to the total once doubled. */
export class Ask {
  readonly n: number;

  constructor(n: number) {
    this.n = n;
  }
}

/** `n` was doubled, giving `doubled`. */
export class Doubled {
  readonly n: number;
  readonly doubled: number;

  constructor(n: number, doubled: number) {
    this.n = n;
    this.doubled = doubled;
  }
}

/** A note, caused once, at the start. */
export class Hello {}

/** That `n` be doubled. Its result is a `Doubled`. */
export class Double {
  readonly n: number;

  constructor(n: number) {
    this.n = n;
  }
}

/** A note of `n`, caused at each ask. */
export class Log {
  readonly n: number;

  constructor(n: number) {
    this.n = n;
  }
}

export type Message = tea.Started | Ask | Doubled;
export type Caused = Hello | Double | Log;

export class View {
  readonly total: number;

  constructor(total: number) {
    this.total = total;
  }
}

export class Asker implements tea.Machine<number, Message, View, Caused> {
  init(): number {
    return 0;
  }

  update(total: number, message: Message): tea.Next<number, Caused> {
    if (message instanceof tea.Started) return [total, [new Hello()]];
    else if (message instanceof Ask) return [total, [new Double(message.n), new Log(message.n)]];
    else return [total + message.doubled, []];
  }

  subscriptions(_total: number): readonly tea.Each<Message>[] {
    return [new tea.Each(tea.Started), new tea.Each(Ask), new tea.Each(Doubled)];
  }

  view(total: number): View {
    return new View(total);
  }
}
