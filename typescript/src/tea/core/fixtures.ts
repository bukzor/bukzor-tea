/** Events and machines that several tests share. */

import { Time } from "./clock.ts";
import { Each } from "./machine.ts";
import type { Machine, Next, Subscription } from "./machine.ts";
import { Sample, Sampled } from "./sampling.ts";
import { Started } from "./started.ts";

/** A numbered tick. */
export class Tick {
  readonly n: number;

  constructor(n: number) {
    this.n = n;
  }
}

/** A tick of another kind. */
export class Tock extends Tick {}

/** A poke, which carries nothing. */
export class Poke {}

/** A reading of a pointer, a second dense source: where it is. */
export class Position {
  readonly x: number;

  constructor(x: number) {
    this.x = x;
  }
}

/** It counts ticks, `by` at a time. Its view is the count. */
export class Counter implements Machine<number, Tick, number> {
  readonly by: number;

  constructor(by: number) {
    this.by = by;
  }

  init(): number {
    return 0;
  }

  update(count: number, _tick: Tick): Next<number> {
    return [count + this.by, []];
  }

  subscriptions(_count: number): readonly Each<Tick>[] {
    return [new Each(Tick)];
  }

  view(count: number): number {
    return count;
  }
}

export type TimeAtTick = Sample<Time, Tick>;
export type WitnessMessage = TimeAtTick | Poke;
export type Witnessed = readonly WitnessMessage[];

/**
 * It sees the time at each tick, and each poke. Its view is every message it
 * was given, in order.
 */
export class Witness implements Machine<Witnessed, WitnessMessage, Witnessed> {
  init(): Witnessed {
    return [];
  }

  update(seen: Witnessed, message: WitnessMessage): Next<Witnessed> {
    return [[...seen, message], []];
  }

  subscriptions(_seen: Witnessed): readonly Subscription<WitnessMessage>[] {
    return [new Sampled(Time, Tick), new Each(Poke)];
  }

  view(seen: Witnessed): Witnessed {
    return seen;
  }
}

/**
 * A witness that holds each of its subscriptions twice, and the time at each
 * tock as well: a tock is a tick.
 */
export class Twice extends Witness {
  override subscriptions(seen: Witnessed): readonly Subscription<WitnessMessage>[] {
    const holds = super.subscriptions(seen);
    return [...holds, ...holds, new Sampled<Time, Tick>(Time, Tock)];
  }
}

export type PokedMessage = Sample<Time, Tick> | Sample<Time, Poke> | Poke;
export type PokedSeen = readonly PokedMessage[];

/**
 * It holds each poke, and the time at each tick; from its first message to its
 * second poke, the time at each poke too. Its view is every message it was
 * given.
 */
export class TimesPokesOnceTicked implements Machine<PokedSeen, PokedMessage, PokedSeen> {
  init(): PokedSeen {
    return [];
  }

  update(seen: PokedSeen, message: PokedMessage): Next<PokedSeen> {
    return [[...seen, message], []];
  }

  subscriptions(seen: PokedSeen): readonly Subscription<PokedMessage>[] {
    const holds = [new Sampled(Time, Tick), new Each(Poke)];
    const pokes = seen.filter((m) => m instanceof Poke).length;
    return seen.length > 0 && pokes < 2 ? [...holds, new Sampled(Time, Poke)] : holds;
  }

  view(seen: PokedSeen): PokedSeen {
    return seen;
  }
}

export type HeldAgainMessage = Sample<Tick, Poke> | Position;
export type HeldAgainSeen = readonly HeldAgainMessage[];

/**
 * It holds each position; and the latest tick at each poke while it has been
 * given an even number of positions, so that one position drops it and the
 * next takes it up again. Its view is every message it was given.
 */
export class HeldAgain implements Machine<HeldAgainSeen, HeldAgainMessage, HeldAgainSeen> {
  init(): HeldAgainSeen {
    return [];
  }

  update(seen: HeldAgainSeen, message: HeldAgainMessage): Next<HeldAgainSeen> {
    return [[...seen, message], []];
  }

  subscriptions(seen: HeldAgainSeen): readonly Subscription<HeldAgainMessage>[] {
    const positions = seen.filter((m) => m instanceof Position).length;
    const sampled = positions % 2 ? [] : [new Sampled(Tick, Poke)];
    return [new Each(Position), ...sampled];
  }

  view(seen: HeldAgainSeen): HeldAgainSeen {
    return seen;
  }
}

export type HeldAgainWithinMessage = Sample<Tick, Poke> | Sample<Tick, Position> | Position;
export type HeldAgainWithinSeen = readonly HeldAgainWithinMessage[];

/**
 * It holds each position, and the latest tick at each position; and the latest
 * tick at each poke, but not just after a position. So at a position, once it
 * has seen a tick, the position drops the latest tick at each poke, and the
 * tick at that position takes it up again, within one event. Its view is every
 * message it was given.
 */
export class HeldAgainWithinAnEvent
  implements Machine<HeldAgainWithinSeen, HeldAgainWithinMessage, HeldAgainWithinSeen>
{
  init(): HeldAgainWithinSeen {
    return [];
  }

  update(seen: HeldAgainWithinSeen, message: HeldAgainWithinMessage): Next<HeldAgainWithinSeen> {
    return [[...seen, message], []];
  }

  subscriptions(seen: HeldAgainWithinSeen): readonly Subscription<HeldAgainWithinMessage>[] {
    const atPositions = [new Each(Position), new Sampled(Tick, Position)];
    return seen.at(-1) instanceof Position
      ? atPositions
      : [...atPositions, new Sampled(Tick, Poke)];
  }

  view(seen: HeldAgainWithinSeen): HeldAgainWithinSeen {
    return seen;
  }
}

/** That `n` be doubled. Its result is a `Doubled`. */
export class Double {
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

/** Not yet started; started, and waiting; or the first doubled. */
export type Doubling = "unstarted" | "started" | number;

/**
 * At the start it causes each of `ns` to be doubled, and keeps the first
 * doubled. It holds the start until then, and `Doubled` from then until it has
 * one. Its view is the first doubled, once it has one.
 */
export class FirstDoubled implements Machine<Doubling, Started | Doubled, number | null, Double> {
  readonly ns: readonly number[];

  constructor(ns: readonly number[]) {
    this.ns = ns;
  }

  init(): Doubling {
    return "unstarted";
  }

  update(_state: Doubling, message: Started | Doubled): Next<Doubling, Double> {
    if (message instanceof Doubled) return [message.doubled, []];
    return ["started", this.ns.map((n) => new Double(n))];
  }

  subscriptions(state: Doubling): readonly Each<Started | Doubled>[] {
    switch (state) {
      case "unstarted":
        return [new Each(Started)];
      case "started":
        return [new Each(Doubled)];
      default:
        return [];
    }
  }

  view(state: Doubling): number | null {
    return typeof state === "number" ? state : null;
  }
}
