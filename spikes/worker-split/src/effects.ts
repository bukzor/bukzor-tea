// The real interpreters, run on the effect side of the split.
import type { Handlers, Sources } from "./types.ts";

export const cmdTypes = ["random", "never"] as const;
export const subTypes = ["every"] as const;

export function makeEffects() {
  const counts = { neverCancelled: 0, everyStopped: 0 };
  const handlers: Handlers = {
    random: (_cmd: { max: number }, reply: (n: number) => void) => reply(4),
    never: () => () => void counts.neverCancelled++,
  };
  const sources: Sources = {
    every: (s: { ms: number }, reply: (r: { time: number }) => void) => {
      const id = setInterval(() => reply({ time: performance.now() }), s.ms);
      return () => (clearInterval(id), void counts.everyStopped++);
    },
  };
  return { handlers, sources, counts };
}
