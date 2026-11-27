// The worker split as an adapter: written against A.1's Handler/Source types only,
// so the same file serves both cores. The update side gets proxy interpreters; the
// effect side runs the real ones.
import type { Cancel, Handler, Handlers, Leaf, Reply, Source, Sources } from "./types.ts";

export type ToEffects =
  | { kind: "cmd"; id: number; cmd: Leaf }
  | { kind: "cancel"; id: number }
  | { kind: "start"; id: number; sub: Leaf }
  | { kind: "stop"; id: number }
  | { kind: "view"; view: unknown };
export type ToUpdate =
  | { kind: "reply"; id: number; value: unknown }
  | { kind: "event"; id: number; value: unknown }
  | { kind: "dispatch"; msg: unknown };

export type Port<In, Out> = {
  postMessage(msg: Out): void;
  on(event: "message", f: (msg: In) => void): unknown;
};

/** Update side. `cmdTypes`/`subTypes` must be listed: proxies are routed by type like any handler. */
export function proxies(
  port: Port<ToUpdate, ToEffects>,
  cmdTypes: readonly string[],
  subTypes: readonly string[],
) {
  let nextId = 0;
  const pending = new Map<number, Reply<unknown>>(); // commands awaiting a reply
  const live = new Map<number, Reply<unknown>>(); // running subscriptions
  let dispatch: (msg: unknown) => void = () => {};
  let dropped = 0;

  const handler: Handler<Leaf, unknown> = (cmd, reply) => {
    const id = nextId++;
    pending.set(id, reply);
    port.postMessage({ kind: "cmd", id, cmd });
    return () => {
      if (pending.delete(id)) port.postMessage({ kind: "cancel", id });
    };
  };
  const source: Source<Leaf, unknown> = (sub, reply) => {
    const id = nextId++;
    live.set(id, reply);
    port.postMessage({ kind: "start", id, sub });
    return () => {
      if (live.delete(id)) port.postMessage({ kind: "stop", id });
    };
  };

  port.on("message", (m) => {
    if (m.kind === "dispatch") return dispatch(m.msg);
    const table = m.kind === "reply" ? pending : live;
    const reply = table.get(m.id);
    if (!reply) return void dropped++; // late: cancelled or stopped while in flight
    if (m.kind === "reply") pending.delete(m.id);
    reply(m.value);
  });

  return {
    handlers: Object.fromEntries(cmdTypes.map((t) => [t, handler])) as Handlers,
    sources: Object.fromEntries(subTypes.map((t) => [t, source])) as Sources,
    render: (view: unknown) => port.postMessage({ kind: "view", view }),
    attach: (d: (msg: unknown) => void) => void (dispatch = d),
    stats: () => ({ pending: pending.size, live: live.size, dropped }),
  };
}

/** Effect side: performs commands, runs sources, receives views. */
export function serve(
  port: Port<ToEffects, ToUpdate>,
  handlers: Handlers,
  sources: Sources,
  onView: (view: unknown) => void,
) {
  const running = new Map<number, Cancel>();
  port.on("message", (m) => {
    if (m.kind === "view") return onView(m.view);
    if (m.kind === "cancel" || m.kind === "stop") {
      running.get(m.id)?.();
      running.delete(m.id);
      return;
    }
    const { id } = m;
    if (m.kind === "start") {
      running.set(id, sources[m.sub.type]!(m.sub, (value) => port.postMessage({ kind: "event", id, value })));
      return;
    }
    let done = false;
    const cancel = handlers[m.cmd.type]!(m.cmd, (value) => {
      done = true;
      running.delete(id);
      port.postMessage({ kind: "reply", id, value });
    });
    if (cancel && !done) running.set(id, cancel);
  });
  return {
    running: () => running.size,
    /** The update side can die without sending `stop`; the effect side must tear down itself. */
    close: () => {
      for (const c of running.values()) c();
      running.clear();
    },
    dispatch: (msg: unknown) => port.postMessage({ kind: "dispatch", msg }),
  };
}
