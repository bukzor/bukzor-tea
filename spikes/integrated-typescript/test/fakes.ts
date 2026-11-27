// Fake interpreters for program 1: a keydown source the test presses, and a
// random handler that replies `max`, synchronously or when the test flushes.
import type { Reply } from "../src/tea.ts";
import type { Key, KeydownSub } from "../src/adapters/keyboard.ts";
import type { RandomInt } from "../src/adapters/random.ts";

export const key = (code: string): Key => ({ code, ctrl: false, alt: false, shift: false, meta: false, repeat: false });

export const fakes = (opts: { async?: boolean } = {}) => {
  const listeners = new Set<Reply<Key>>();
  const pending: (() => void)[] = [];
  let starts = 0;
  return {
    press: (code: string) => [...listeners].forEach((l) => l(key(code))),
    flush: () => pending.splice(0).forEach((f) => f()),
    starts: () => starts,
    listening: () => listeners.size,
    sources: {
      keydown: (_s: KeydownSub, reply: Reply<Key>) => {
        starts++;
        listeners.add(reply);
        return () => void listeners.delete(reply);
      },
    },
    handlers: {
      "random/int": (q: RandomInt, reply: Reply<number>) =>
        opts.async ? void pending.push(() => reply(q.max)) : reply(q.max),
    },
  };
};
