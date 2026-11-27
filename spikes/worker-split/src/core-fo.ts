// First-order core: commands and subscriptions are data; replies are routed by a tag path.
import type { Cancel, Handle, Handlers, Leaf, RunOptions, Sources } from "./types.ts";

export type Cmd =
  | { kind: "none" }
  | { kind: "batch"; items: Cmd[] }
  | { kind: "tag"; tag: string; inner: Cmd }
  | Leaf;
export type Sub = Cmd;

export const none: Cmd = { kind: "none" };
export const batch = (...items: Cmd[]): Cmd => ({ kind: "batch", items });
/** Data form of `x => ({type: tag, value: x})`. */
export const tag = (tag: string, inner: Cmd): Cmd => ({ kind: "tag", tag, inner });

export type Program<Model, Msg, View> = {
  init: () => [Model, Cmd];
  update: (msg: Msg, model: Model) => [Model, Cmd];
  subscriptions: (model: Model) => Sub;
  view?: (model: Model) => View;
};

type Routed = { path: string[]; leaf: Leaf };

export function flatten(c: Cmd, path: string[] = [], out: Routed[] = []): Routed[] {
  if (!("kind" in c)) return out.push({ path, leaf: c }), out;
  const w = c as Exclude<Cmd, Leaf>;
  if (w.kind === "batch") for (const i of w.items) flatten(i, path, out);
  else if (w.kind === "tag") flatten(w.inner, [...path, w.tag], out);
  return out;
}

export function wrap(path: string[], reply: unknown): unknown {
  return path.reduceRight<unknown>((value, type) => ({ type, value }), reply);
}

export function run<Model, Msg, View>(
  program: Program<Model, Msg, View>,
  handlers: Handlers,
  sources: Sources,
  opts: RunOptions<View> = {},
): Handle<Msg> {
  let [model, initCmd] = program.init();
  const queue: Msg[] = [];
  const inflight = new Set<{ cancel?: Cancel }>();
  const live = new Map<string, Cancel>();
  let draining = false;
  let stopped = false;

  const perform = (cmd: Cmd) => {
    for (const { path, leaf } of flatten(cmd)) {
      const entry: { cancel?: Cancel } = {};
      let done = false;
      inflight.add(entry);
      const cancel = handlers[leaf.type]!(leaf, (r: unknown) => {
        if (done || stopped) return;
        done = true;
        inflight.delete(entry);
        dispatch(wrap(path, r) as Msg);
      });
      if (done) continue;
      if (cancel) entry.cancel = cancel;
    }
  };

  const reconcile = () => {
    const want = new Map<string, Routed>();
    for (const r of flatten(program.subscriptions(model))) want.set(JSON.stringify(r), r);
    for (const [key, stop] of live) if (!want.has(key)) (live.delete(key), stop());
    for (const [key, { path, leaf }] of want) {
      if (live.has(key)) continue;
      live.set(key, sources[leaf.type]!(leaf, (r: unknown) => dispatch(wrap(path, r) as Msg)));
    }
  };

  const dispatch = (msg: Msg) => {
    if (stopped) return;
    queue.push(msg);
    if (draining) return;
    draining = true;
    try {
      for (let m = queue.shift(); m !== undefined; m = queue.shift()) {
        const [next, cmd] = program.update(m, model);
        model = next;
        perform(cmd);
      }
    } finally {
      draining = false;
    }
    reconcile();
    if (program.view && opts.render) opts.render(program.view(model));
  };

  const stop = () => {
    stopped = true;
    for (const s of live.values()) s();
    live.clear();
    for (const e of inflight) e.cancel?.();
    inflight.clear();
  };

  perform(initCmd);
  reconcile();
  if (program.view && opts.render) opts.render(program.view(model));
  return { dispatch, stop };
}
