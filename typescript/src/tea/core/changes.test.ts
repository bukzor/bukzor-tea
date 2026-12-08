import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { Changes, Hold, Show } from "./changes.ts";
import { Poke, Tick } from "./fixtures.ts";
import { Output } from "./loop.ts";
import { Each } from "./machine.ts";
import type { Subscription } from "./machine.ts";

describe("Changes", () => {
  it("gives hold and show only when what they name changes", () => {
    const on = [new Each(Poke), new Each(Tick)];
    const off = [new Each(Poke)];
    const outputs: [readonly Subscription<unknown>[], readonly boolean[]][] = [
      [off, [false]],
      [on, [true]],
      [[...on].reverse(), [true]],
      [off, [false]],
    ];

    let changes = new Changes<readonly boolean[]>();
    const given: (Hold | Show<readonly boolean[]>)[] = [];
    for (const [subscriptions, view] of outputs) {
      const [next, more] = changes.step(new Output([], subscriptions, view));
      changes = next;
      given.push(...more);
    }

    assert.deepEqual(given, [
      ...[new Hold([Poke]), new Show([false])],
      ...[new Hold([Poke, Tick]), new Show([true])],
      ...[new Hold([Poke]), new Show([false])],
    ]);
  });

  it("shows a view unless it is equal to the one shown", () => {
    const cases: [readonly unknown[], readonly unknown[]][] = [
      [[true, 1], [true, 1]],
      [[Number.NaN, Number.NaN], [Number.NaN]],
    ];
    for (const [views, shown] of cases) {
      let changes = new Changes<unknown>();
      const given: (Hold | Show<unknown>)[] = [];
      for (const view of views) {
        const [next, more] = changes.step(new Output([], [], view));
        changes = next;
        given.push(...more);
      }
      assert.deepEqual(given, [new Hold([]), ...shown.map((view) => new Show(view))]);
    }
  });
});
