// Minimal stand-in core: just enough of the spec to drive program 2.
// First-order: a command or subscription is `{type, reply?}`; a reply `r`
// becomes the message `{type: reply, value: r}`. Reply typing (T2/T3) is
// deliberately loose here; only routing, ordering (F8) and lifecycle (F9)
// are modelled.

export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;

export type Tagged = { type: string; reply?: string };

export type Program<Model, Msg, Cmd extends Tagged, Sub extends Tagged> = {
  init: () => [Model, Cmd[]];
  update: (msg: Msg, model: Model) => [Model, Cmd[]];
  subscriptions: (model: Model) => Sub[];
};

export type Handlers<Cmd extends Tagged> = {
  [K in Cmd["type"]]: Handler<Extract<Cmd, { type: K }>, unknown>;
};
export type Sources<Sub extends Tagged> = {
  [K in Sub["type"]]: Source<Extract<Sub, { type: K }>, unknown>;
};

export type Interpreters<Model, Cmd extends Tagged, Sub extends Tagged> = {
  handlers: Handlers<Cmd>;
  sources: Sources<Sub>;
  render?: (model: Model) => void;
};

export type Handle<Msg> = { dispatch: (msg: Msg) => void; stop: () => void };

export function run<Model, Msg, Cmd extends Tagged, Sub extends Tagged>(
  program: Program<Model, Msg, Cmd, Sub>,
  interp: Interpreters<Model, Cmd, Sub>,
): Handle<Msg> {
  let stopped = false;
  let draining = false;
  const queue: Msg[] = [];
  const inflight = new Set<Cancel>();
  const live = new Map<string, Cancel>();

  const replier = (tag: string | undefined) => (value: unknown) => {
    if (tag !== undefined) dispatch({ type: tag, value } as Msg);
  };

  const perform = (cmds: Cmd[]) => {
    for (const cmd of cmds) {
      const h = interp.handlers[cmd.type as Cmd["type"]] as Handler<Cmd, unknown>;
      let cancel: Cancel | void = undefined;
      let done = false;
      const reply = replier(cmd.reply);
      cancel = h(cmd, (v) => {
        done = true;
        if (cancel) inflight.delete(cancel);
        reply(v);
      });
      if (cancel && !done) inflight.add(cancel);
    }
  };

  const reconcile = () => {
    const want = new Map(program.subscriptions(model).map((s) => [JSON.stringify(s), s]));
    for (const [key, stop] of live) if (!want.has(key)) (live.delete(key), stop());
    for (const [key, sub] of want) {
      if (live.has(key)) continue;
      const src = interp.sources[sub.type as Sub["type"]] as Source<Sub, unknown>;
      live.set(key, src(sub, replier(sub.reply)));
    }
  };

  function dispatch(msg: Msg) {
    if (stopped) return;
    queue.push(msg);
    if (draining) return;
    draining = true;
    try {
      for (let m = queue.shift(); m !== undefined; m = queue.shift()) {
        const [next, cmds] = program.update(m, model);
        model = next;
        perform(cmds);
        if (stopped) return;
      }
      reconcile();
      interp.render?.(model);
    } finally {
      draining = false;
    }
  }

  let [model, initCmds] = program.init();
  draining = true;
  perform(initCmds);
  draining = false;
  const pending = queue.splice(0);
  reconcile();
  interp.render?.(model);
  for (const m of pending) dispatch(m);

  return {
    dispatch,
    stop() {
      stopped = true;
      for (const stop of live.values()) stop();
      live.clear();
      for (const cancel of inflight) cancel();
      inflight.clear();
    },
  };
}
