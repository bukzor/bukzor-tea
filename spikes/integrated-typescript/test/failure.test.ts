// Fail-stop: a throw from `update`, from a handler, and from `update` running
// inside a reply that an adapter made in its own `try`. After each, where did
// the error surface, and what state is the instance in?
import { test } from "node:test";
import { deepStrictEqual, equal, throws } from "node:assert/strict";
import { Cmd, cmd, type Desc, program, type Reply, run, sub, Sub, variant } from "../src/tea.ts";

interface Fetch extends Desc<number> { readonly type: "fetch"; readonly n: number }
interface Ticks extends Desc<number> { readonly type: "ticks" }
type Msg =
  | { readonly type: "Fetch"; readonly n: number }
  | { readonly type: "Got"; readonly value: number }
  | { readonly type: "Tick"; readonly value: number };
const Got = variant<Msg>()({ type: "Got" });
const Tick = variant<Msg>()({ type: "Tick" });

// `update` throws on a reply of 13, and on nothing else.
const p = program({
  init: [{ got: [] as readonly number[] }, Cmd.none],
  update: (msg: Msg, m: { readonly got: readonly number[] }) => {
    if (msg.type === "Fetch") return [m, Cmd.map(Got, cmd<Fetch>({ type: "fetch", n: msg.n }))];
    if (msg.type === "Got" && msg.value === 13) throw new Error("bug in update");
    return [{ got: [...m.got, msg.value] }, Cmd.none];
  },
  subscriptions: () => Sub.map(Tick, sub<Ticks>({ type: "ticks" })),
});

const rig = (fetch: (q: Fetch, reply: Reply<number>) => (() => void) | void) => {
  const log: string[] = [];
  const h = run(p, {
    handlers: { fetch },
    sources: { ticks: () => (log.push("ticks start"), () => log.push("ticks stop")) },
  });
  return { h, log };
};

test("a throw from update, on a dispatch from outside: thrown to the dispatcher, recorded, stopped", () => {
  const { h, log } = rig((q, reply) => reply(q.n));
  h.dispatch({ type: "Fetch", n: 1 });
  const bug = /bug in update/;
  throws(() => h.dispatch({ type: "Got", value: 13 }), bug);
  throws(() => { throw h.failure()!.error; }, bug);
  deepStrictEqual(h.model(), { got: [1] }); // last good value
  deepStrictEqual(log, ["ticks start", "ticks stop"]);
  h.dispatch({ type: "Got", value: 2 }); // dropped
  deepStrictEqual(h.model(), { got: [1] });
});

test("a throw from a handler: thrown to whoever dispatched, recorded, in-flight cancelled", () => {
  let cancelled = 0;
  const { h, log } = rig((q) => {
    if (q.n === 99) throw new Error("bug in handler");
    return () => cancelled++;
  });
  h.dispatch({ type: "Fetch", n: 1 }); // in flight, never replies
  throws(() => h.dispatch({ type: "Fetch", n: 99 }), /bug in handler/);
  equal(cancelled, 1);
  deepStrictEqual(log, ["ticks start", "ticks stop"]);
  equal(String(h.failure()?.error), "Error: bug in handler");
});

test("a throw from update inside an adapter's try: the adapter swallows it; only the record shows it", async () => {
  let fallbacks = 0;
  const { h, log } = rig((q, reply) => {
    Promise.resolve(q.n)
      .then(reply) // update runs in here, synchronously, and throws
      .catch(() => (fallbacks++, reply(-1))); // meant for the fetch; dropped: one reply per command
  });
  h.dispatch({ type: "Fetch", n: 13 });
  await new Promise((r) => setImmediate(r));
  equal(fallbacks, 1); // the adapter's catch ran
  deepStrictEqual(h.model(), { got: [] });
  deepStrictEqual(log, ["ticks start", "ticks stop"]);
  equal(String(h.failure()?.error), "Error: bug in update"); // nothing else reports it
});

test("a throw while starting: run throws, and sources it had started are stopped", () => {
  const log: string[] = [];
  throws(() =>
    run(p, {
      handlers: { fetch: () => {} },
      sources: { ticks: () => (log.push("ticks start"), () => log.push("ticks stop")) },
      render: () => { throw new Error("bug in render"); },
    }), /bug in render/);
  deepStrictEqual(log, ["ticks start", "ticks stop"]);
});

test("a throw from observe is caught by the same clause", () => {
  const h = run(p, {
    handlers: { fetch: (q, reply) => reply(q.n) },
    sources: { ticks: () => () => {} },
    observe: (msg) => { if (msg.type === "Got") throw new Error("bug in observe"); },
  });
  throws(() => h.dispatch({ type: "Fetch", n: 1 }), /bug in observe/);
  deepStrictEqual(h.model(), { got: [1] }); // observe runs after the model advanced
  h.dispatch({ type: "Fetch", n: 2 });
  deepStrictEqual(h.model(), { got: [1] });
});
