// End to end in Node: program 1 under the real runtime with fake interpreters.
import { test } from "node:test";
import { deepStrictEqual } from "node:assert/strict";
import { run, type Reply } from "../src/tea.ts";
import type { Key } from "../src/adapters/keyboard.ts";
import { app } from "../src/app.ts";
import { list } from "../src/keyed.ts";

const key = (code: string): Key => ({ code, ctrl: false, alt: false, shift: false, meta: false, repeat: false });

const fakes = () => {
  const listeners = new Set<Reply<Key>>();
  let starts = 0;
  return {
    press: (code: string) => [...listeners].forEach((l) => l(key(code))),
    starts: () => starts,
    sources: {
      keydown: (_s: { type: "keydown" }, reply: Reply<Key>) => {
        starts++;
        listeners.add(reply);
        return () => listeners.delete(reply);
      },
    },
    handlers: { "random/int": (q: { max: number }, reply: Reply<number>) => reply(q.max) },
  };
};

test("keydown and a reply-producing command route through two levels", () => {
  const f = fakes();
  const h = run(app, { handlers: f.handlers, sources: f.sources });
  f.press("ArrowUp");
  deepStrictEqual(h.model(), { panel: { counter: { count: 1, step: 1 } } });
  f.press("KeyR"); // random/int replies max = 10 synchronously
  f.press("ArrowUp");
  deepStrictEqual(h.model(), { panel: { counter: { count: 11, step: 10 } } });
  deepStrictEqual(f.starts(), 1);
  h.stop();
  f.press("ArrowUp");
  deepStrictEqual(h.model().panel.counter.count, 11);
});

test("keyed children get one source each, routed by bound id", () => {
  const f = fakes();
  const h = run(list, { handlers: f.handlers, sources: f.sources });
  deepStrictEqual(f.starts(), 2);
  f.press("KeyR");
  f.press("ArrowDown");
  deepStrictEqual(h.model().counters, [{ count: -10, step: 10 }, { count: -10, step: 10 }]);
  h.stop();
});
