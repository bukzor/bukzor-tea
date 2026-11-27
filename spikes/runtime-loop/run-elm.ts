// Runtime loop for the Elm-style branch of D1: a `map` wrapper holds the
// function that turns a reply into a message. Measured against run.ts by diff.
// Types are deliberately loose; the type-level design is another spike's.

export type Desc = { readonly type: string; readonly [k: string]: unknown };
export type Reply = (reply: unknown) => void;
export type Cancel = () => void;
export type Handler = (cmd: Desc, reply: Reply) => Cancel | void;
export type Source = (sub: Desc, reply: Reply) => Cancel;

export const none: Desc = { type: "none" };
export const batch = (...items: Desc[]): Desc => ({ type: "batch", items });
/** `key` names the wrapper for subscription identity, since `f` cannot be compared (D2). */
export const map = (key: string, f: (r: unknown) => unknown, inner: Desc): Desc => ({ type: "map", key, f, inner });

export type Program<M> = {
  init: readonly [M, Desc];
  update: (msg: unknown, model: M) => readonly [M, Desc];
  subscriptions: (model: M) => Desc;
};
export type Step<M> = { msg: unknown; before: M; after: M; cmd: Desc };
export type Options<M> = {
  handlers: Readonly<Record<string, Handler>>;
  sources: Readonly<Record<string, Source>>;
  render?: (model: M, dispatch: (msg: unknown) => void) => void;
  observe?: (step: Step<M>) => void;
};

type Fn = (r: unknown) => unknown;
type Leaf = { keys: string[]; fs: Fn[]; desc: Desc };

/** Flattens a command or subscription tree; `fs` lists innermost first. */
function leaves(d: Desc, keys: string[] = [], fs: Fn[] = [], out: Leaf[] = []): Leaf[] {
  if (d.type === "batch") for (const x of d.items as Desc[]) leaves(x, keys, fs, out);
  else if (d.type === "map") leaves(d.inner as Desc, [d.key as string, ...keys], [d.f as Fn, ...fs], out);
  else if (d.type !== "none") out.push({ keys, fs, desc: d });
  return out;
}

/** Structural identity: JSON with sorted keys. */
export function key(v: unknown): string {
  if (Array.isArray(v)) return `[${v.map(key).join(",")}]`;
  if (v === null || typeof v !== "object") return JSON.stringify(v) ?? "undefined";
  const o = v as Record<string, unknown>;
  return `{${Object.keys(o).sort().map((k) => `${JSON.stringify(k)}:${key(o[k])}`).join(",")}}`;
}

export function run<M>(program: Program<M>, opts: Options<M>) {
  let model = program.init[0];
  const queue: unknown[] = [];
  let draining = false;
  let stopped = false;
  const inflight = new Set<Cancel>();
  const live = new Map<string, { stop: Cancel; fs: Fn[] }>();

  const route = (fs: () => Fn[]): Reply => (r) => dispatch(fs().reduce((x, f) => f(x), r));
  const lookup = <T>(table: Readonly<Record<string, T>>, type: string): T => {
    const found = table[type];
    if (!found) throw new Error(`no interpreter for "${type}"`);
    return found;
  };

  function perform(cmd: Desc) {
    for (const { fs, desc } of leaves(cmd)) {
      const send = route(() => fs);
      let done = false;
      let cancel: Cancel | void = undefined; // a synchronous reply runs before this is assigned
      cancel = lookup(opts.handlers, desc.type)(desc, (r) => {
        if (done) return; // a handler replies at most once
        done = true;
        if (cancel) inflight.delete(cancel);
        send(r);
      });
      if (cancel && !done) inflight.add(cancel);
    }
  }

  function reconcile() {
    const want = new Map<string, Leaf>();
    for (const l of leaves(program.subscriptions(model))) want.set(key([l.keys, l.desc]), l);
    for (const [k, { stop }] of live) if (!want.has(k)) (live.delete(k), stop());
    for (const [k, { fs, desc }] of want) {
      const old = live.get(k);
      if (old) { old.fs = fs; continue; } // same identity, possibly new closures
      const entry = { stop: () => {}, fs };
      const send = route(() => entry.fs);
      let on = true;
      const stop = lookup(opts.sources, desc.type)(desc, (r) => on && send(r));
      entry.stop = () => ((on = false), stop());
      live.set(k, entry);
    }
  }

  function drain(first?: () => void) {
    draining = true;
    try {
      first?.();
      do {
        while (queue.length) {
          const msg = queue.shift();
          const before = model;
          const [after, cmd] = program.update(msg, model);
          model = after;
          opts.observe?.({ msg, before, after, cmd });
          perform(cmd);
        }
        if (stopped) return;
        reconcile();
        if (queue.length) continue; // a source replied while starting
        opts.render?.(model, dispatch);
      } while (queue.length);
    } finally {
      draining = false;
    }
  }

  function dispatch(msg: unknown) {
    if (stopped) return;
    queue.push(msg);
    if (!draining) drain();
  }

  function stop() {
    if (stopped) return;
    stopped = true;
    queue.length = 0;
    for (const s of live.values()) s.stop();
    for (const c of inflight) c();
    live.clear();
    inflight.clear();
  }

  drain(() => perform(program.init[1]));
  return { dispatch, stop, model: () => model, live: () => [...live.keys()], inflight: () => inflight.size };
}
