import { test } from "node:test";
import assert from "node:assert/strict";
import { batch, key, none, run, tag, type Desc, type Handler, type Program, type Reply, type Source, type Step } from "./run.ts";

type Msg = { type: string; value?: unknown };
const msg = (m: unknown) => m as Msg;

/** A program whose update is a lookup table: message type -> [model change, command]. */
function prog<M>(init: M, update: (m: Msg, model: M) => readonly [M, Desc], subs: (model: M) => Desc = () => none, cmd: Desc = none): Program<M> {
  return { init: [init, cmd], update: (m, model) => update(msg(m), model), subscriptions: subs };
}

/** Replies synchronously with `cmd.value`. */
const now: Handler = (cmd, reply) => reply(cmd.value);
/** Holds replies until the test releases them. */
function deferred() {
  const pending: Array<{ cmd: Desc; reply: Reply }> = [];
  const cancelled: Desc[] = [];
  const handler: Handler = (cmd, reply) => {
    pending.push({ cmd, reply });
    return () => cancelled.push(cmd);
  };
  return { handler, pending, cancelled };
}
/** A source whose live instances the test can fire. */
function manual() {
  const live = new Map<Desc, Reply>();
  const log: string[] = [];
  const source: Source = (sub, reply) => {
    live.set(sub, reply);
    log.push(`start ${key(sub)}`);
    return () => (live.delete(sub), log.push(`stop ${key(sub)}`));
  };
  return { source, live, log };
}

// ---------------------------------------------------------------- ordering

test("ordering: a synchronous reply is queued behind the current message, then one reconcile and one render", () => {
  const trace: string[] = [];
  const h = run(
    prog(0, (m, n) => (trace.push(`update ${m.type}`), m.type === "go" ? [n + 1, tag("got", { type: "now", value: 1 })] : [n + 10, none]), (n) => (trace.push(`subs ${n}`), none)),
    { handlers: { now: (c, r) => (trace.push("handler"), now(c, r)) }, sources: {}, render: (n) => trace.push(`render ${n}`) },
  );
  trace.length = 0;
  h.dispatch({ type: "go" });
  assert.deepEqual(trace, ["update go", "handler", "update got", "subs 11", "render 11"]);
});

test("ordering: three messages queued before the first is processed get one reconcile and one render", () => {
  const trace: string[] = [];
  const cmd = batch(...[1, 2, 3].map((value) => tag("got", { type: "now", value })));
  run(
    prog<number[]>([], (m, xs) => (trace.push(`update ${m.value}`), [[...xs, m.value as number], none]), () => (trace.push("subs"), none), cmd),
    { handlers: { now }, sources: {}, render: (xs) => trace.push(`render ${xs}`) },
  );
  assert.deepEqual(trace, ["update 1", "update 2", "update 3", "subs", "render 1,2,3"]);
});

test("ordering: three dispatches from outside a drain are three drains, so three renders", () => {
  const renders: number[] = [];
  const h = run(prog(0, (_m, n) => [n + 1, none]), { handlers: {}, sources: {}, render: (n) => renders.push(n) });
  h.dispatch({ type: "a" });
  h.dispatch({ type: "b" });
  h.dispatch({ type: "c" });
  assert.deepEqual(renders, [0, 1, 2, 3]);
});

test("ordering: a dispatch from inside render is processed after render returns, then render runs again", () => {
  const trace: string[] = [];
  const h = run(prog(0, (m, n) => (trace.push(`update ${m.type}`), [n + 1, none])), {
    handlers: {},
    sources: {},
    render: (n, dispatch) => {
      trace.push(`render ${n}`);
      if (n === 1) dispatch({ type: "from-render" });
      trace.push(`render ${n} returns`);
    },
  });
  trace.length = 0;
  h.dispatch({ type: "go" });
  assert.deepEqual(trace, ["update go", "render 1", "render 1 returns", "update from-render", "render 2", "render 2 returns"]);
});

test("ordering: a reply from inside a source's start is processed after reconcile, and render never sees the stale model", () => {
  const renders: string[] = [];
  const eager: Source = (sub, reply) => (reply(sub.value), () => {});
  run(
    prog("idle", (m) => [`got ${m.value}`, none], (s) => (s === "idle" ? tag("got", { type: "eager", value: 7 }) : none)),
    { handlers: {}, sources: { eager }, render: (s) => renders.push(s) },
  );
  assert.deepEqual(renders, ["got 7"]);
});

// ---------------------------------------------------------------- microtask

test("microtask: with a synchronous drain, update's throw lands in whichever handler called reply", async () => {
  const caught: unknown[] = [];
  // The common promise idiom: `.then(reply).catch(...)`. The catch is meant for
  // the fetch, but it also catches the throw from `update`, which runs inside `reply`.
  const fetchish: Handler = (_cmd, reply) => {
    Promise.resolve("data").then(reply).catch((e) => (caught.push(e), reply("fallback")));
  };
  const seen: unknown[] = [];
  const h = run(
    prog("start", (m, s) => {
      seen.push(m.value);
      if (m.value === "data") throw new Error("bug in update");
      return [s, none];
    }, () => none, tag("got", { type: "fetchish" })),
    { handlers: { fetchish }, sources: {} },
  );
  await new Promise((r) => setTimeout(r, 0));
  assert.equal((caught[0] as Error).message, "bug in update");
  assert.deepEqual(seen, ["data"], "the fallback reply is dropped: the handler had already replied once");
  assert.equal(h.model(), "start");
});

test("routing: a reply passes through tags innermost first, so nesting needs no other mechanism", () => {
  const msgs: unknown[] = [];
  run(prog(0, (m, n) => (msgs.push(m), [n, none]), () => none, tag("parent", tag("child", { type: "now", value: "k" }))), { handlers: { now }, sources: {} });
  assert.deepEqual(msgs, [{ type: "parent", value: { type: "child", value: "k" } }]);
});

// ---------------------------------------------------------------- identity

test("identity: key order does not restart a source; naive JSON.stringify would", () => {
  const m = manual();
  const h = run(
    prog(0, (_m, n) => [n + 1, none], (n) => (n % 2 ? { type: "timer", ms: 10, id: 1 } : { id: 1, ms: 10, type: "timer" })),
    { handlers: {}, sources: { timer: m.source } },
  );
  h.dispatch({ type: "tick" });
  assert.deepEqual(m.log, ['start {"id":1,"ms":10,"type":"timer"}']);
  assert.notEqual(JSON.stringify({ a: 1, b: 2 }), JSON.stringify({ b: 2, a: 1 }));
});

test("identity: a changed parameter stops the old source before starting the new one", () => {
  const m = manual();
  const h = run(prog(1, (_m, n) => [n + 1, none], (n) => ({ type: "timer", ms: n })), { handlers: {}, sources: { timer: m.source } });
  h.dispatch({ type: "tick" });
  assert.deepEqual(m.log, ['start {"ms":1,"type":"timer"}', 'stop {"ms":1,"type":"timer"}', 'start {"ms":2,"type":"timer"}']);
});

test("identity: values outside JSON collide or throw", () => {
  assert.equal(key({ x: NaN }), key({ x: null }), "NaN and null are one subscription");
  assert.equal(key({ x: -0 }), key({ x: 0 }));
  assert.equal(key({ at: new Date(0) }), key({ at: new Date(1) }), "every Date is {}");
  assert.equal(key({ m: new Map([[1, 2]]) }), key({ m: new Map() }), "every Map is {}");
  assert.equal(key({ f: () => 1 }), key({ f: () => 2 }));
  assert.notEqual(key({ x: undefined }), key({}), "an undefined field is not a missing one");
  assert.throws(() => key({ n: 1n }), TypeError);
});

test("identity: two children wanting one source get two instances, distinguished by their tags", () => {
  const m = manual();
  const msgs: unknown[] = [];
  run(
    prog(0, (x, n) => (msgs.push(x), [n, none]), () => batch(tag("left", { type: "keydown" }), tag("right", { type: "keydown" }))),
    { handlers: {}, sources: { keydown: m.source } },
  );
  assert.equal(m.live.size, 2);
  for (const reply of m.live.values()) reply("k");
  assert.deepEqual(msgs, [{ type: "left", value: "k" }, { type: "right", value: "k" }]);
});

test("identity: two identical tagged subscriptions collapse to one instance, so one message per event", () => {
  const m = manual();
  const msgs: unknown[] = [];
  const item = tag("item", { type: "keydown" });
  run(prog(0, (x, n) => (msgs.push(x), [n, none]), () => batch(item, item)), { handlers: {}, sources: { keydown: m.source } });
  assert.equal(m.live.size, 1);
  for (const reply of m.live.values()) reply("k");
  assert.equal(msgs.length, 1);
});

// ---------------------------------------------------------------- failure

test("failure: update throws mid-drain -- model keeps the last good value, the rest of the queue waits for the next dispatch", () => {
  const trace: string[] = [];
  const three = batch(...[1, "boom", 3].map((value) => tag("got", { type: "now", value })));
  const h = run(
    prog<unknown[]>([], (m, xs) => {
      if (m.type === "go") return [xs, three];
      if (m.value === "boom") throw new Error("boom");
      return [[...xs, m.value ?? m.type], none];
    }, () => (trace.push("subs"), none)),
    { handlers: { now }, sources: {}, render: (xs) => trace.push(`render ${xs}`) },
  );
  trace.length = 0;
  assert.throws(() => h.dispatch({ type: "go" }), /boom/);
  assert.deepEqual(h.model(), [1]);
  assert.deepEqual(trace, [], "no reconcile, no render: subscriptions and view are stale");
  h.dispatch({ type: "later" });
  assert.deepEqual(h.model(), [1, 3, "later"], "3 was stranded until an unrelated dispatch");
});

test("failure: a handler throws -- the model has advanced and been observed, the rest of the batch is skipped, no render", () => {
  const performed: string[] = [];
  const steps: Step<number>[] = [];
  const renders: number[] = [];
  const h = run(prog(0, (m, n) => (m.type === "go" ? [n + 1, batch({ type: "bad" }, { type: "ok" })] : [n, none])), {
    handlers: { bad: () => { throw new Error("handler"); }, ok: () => void performed.push("ok") },
    sources: {},
    render: (n) => renders.push(n),
    observe: (s) => steps.push(s),
  });
  assert.throws(() => h.dispatch({ type: "go" }), /handler/);
  assert.equal(h.model(), 1);
  assert.equal(steps.length, 1);
  assert.deepEqual(performed, []);
  assert.deepEqual(renders, [0]);
});

test("failure: a missing interpreter is a runtime throw at first use", () => {
  assert.throws(() => run(prog(0, (_m, n) => [n, none], () => none, { type: "nope" }), { handlers: {}, sources: {} }), /no interpreter for "nope"/);
});

// ---------------------------------------------------------------- lifecycle

test("lifecycle: a command that never replies stays in flight until stop, which cancels it", () => {
  const d = deferred();
  const h = run(prog(0, (_m, n) => [n, none], () => none, { type: "slow" }), { handlers: { slow: d.handler }, sources: {} });
  assert.equal(h.inflight(), 1);
  h.stop();
  assert.deepEqual(d.cancelled, [{ type: "slow" }]);
  assert.equal(h.inflight(), 0);
});

test("lifecycle: a handler that replies synchronously and also returns a cancel is not left in flight", () => {
  const both: Handler = (cmd, reply) => (reply(cmd.value), () => {});
  const h = run(prog(0, (_m, n) => [n, none], () => none, { type: "both", value: 1 }), { handlers: { both }, sources: {} });
  assert.equal(h.inflight(), 0);
});

test("lifecycle: a handler that returns no cancel is never tracked", () => {
  const h = run(prog(0, (_m, n) => [n, none], () => none, { type: "fire" }), { handlers: { fire: () => {} }, sources: {} });
  assert.equal(h.inflight(), 0);
});

test("lifecycle: a reply releases the in-flight entry; a second reply is dropped", () => {
  const d = deferred();
  const msgs: unknown[] = [];
  const h = run(prog(0, (m, n) => (msgs.push(m), [n, none]), () => none, tag("got", { type: "slow" })), { handlers: { slow: d.handler }, sources: {} });
  d.pending[0]!.reply(1);
  d.pending[0]!.reply(2);
  assert.equal(h.inflight(), 0);
  assert.deepEqual(msgs, [{ type: "got", value: 1 }]);
});

test("lifecycle: a reply from a stopped subscription is dropped", () => {
  const m = manual();
  const msgs: unknown[] = [];
  const h = run(prog(true, (x, on) => (msgs.push(x), [false, none]), (on) => (on ? { type: "keydown" } : none)), { handlers: {}, sources: { keydown: m.source } });
  const [reply] = [...m.live.values()];
  h.dispatch({ type: "off" });
  reply!("late");
  assert.deepEqual(msgs, [{ type: "off" }]);
});

test("lifecycle: after stop, sources are stopped, commands cancelled, and replies and dispatches dropped", () => {
  const m = manual();
  const d = deferred();
  const msgs: unknown[] = [];
  const h = run(prog(0, (x, n) => (msgs.push(x), [n, none]), () => ({ type: "keydown" }), { type: "slow" }), {
    handlers: { slow: d.handler },
    sources: { keydown: m.source },
  });
  const [reply] = [...m.live.values()];
  h.stop();
  reply!("late");
  d.pending[0]!.reply("late");
  h.dispatch({ type: "late" });
  assert.deepEqual(msgs, []);
  assert.deepEqual(m.log.at(-1), 'stop {"type":"keydown"}');
  assert.equal(d.cancelled.length, 1);
});

test("lifecycle: stop from inside render ends the drain", () => {
  const seen: unknown[] = [];
  let h: ReturnType<typeof run> | undefined;
  h = run(prog(0, (x, n) => (seen.push(x), [n + 1, none])), {
    handlers: {},
    sources: {},
    render: (n, dispatch) => { if (n === 1) (dispatch({ type: "queued" }), h!.stop()); },
  });
  h.dispatch({ type: "go" });
  assert.deepEqual(seen, [{ type: "go" }]);
});

test("lifecycle: instances share nothing", () => {
  const a = run(prog(0, (_m, n) => [n + 1, none]), { handlers: {}, sources: {} });
  const b = run(prog(0, (_m, n) => [n + 1, none]), { handlers: {}, sources: {} });
  a.dispatch({ type: "x" });
  assert.deepEqual([a.model(), b.model()], [1, 0]);
});

// ---------------------------------------------------------------- Q3

test("Q3: the observe log alone rebuilds the final model, with no handlers", () => {
  const d = deferred();
  const counter = prog(
    { n: 0, saved: 0 },
    (m, s) => {
      if (m.type === "inc") return [{ ...s, n: s.n + 1 }, tag("saved", { type: "save", n: s.n + 1 })];
      if (m.type === "saved") return [{ ...s, saved: m.value as number }, none];
      return [s, none];
    },
  );
  const log: Step<{ n: number; saved: number }>[] = [];
  const live = run(counter, { handlers: { save: d.handler }, sources: {}, observe: (s) => log.push(s) });
  live.dispatch({ type: "inc" });
  live.dispatch({ type: "inc" });
  d.pending[1]!.reply(2);
  d.pending[0]!.reply(1); // out of order on purpose
  const recorded = JSON.parse(JSON.stringify(log.map((s) => s.msg)));
  const replayed = recorded.reduce((s: { n: number; saved: number }, m: unknown) => counter.update(m, s)[0], counter.init[0]);
  assert.deepEqual(replayed, live.model());
  assert.deepEqual(live.model(), { n: 2, saved: 1 });
  assert.deepEqual(log[0]!.cmd, { type: "tag", tag: "saved", inner: { type: "save", n: 1 } }, "commands are logged as plain data");
});
