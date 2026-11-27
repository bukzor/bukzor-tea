// Each @ts-expect-error marks a mistake the design must reject. The README
// quotes the message each one produces.
import { Cmd, Sub, program, run, variant } from "./tea.ts";
import { app } from "./app.ts";
import * as C from "./counter.ts";
import * as P from "./panel.ts";
import * as keyboard from "./adapters/keyboard.ts";
import * as random from "./adapters/random.ts";

// X1. An arbitrary closure as a mapper.
// @ts-expect-error X1
Cmd.map((n: number) => ({ type: "Step" as const, value: n }), random.randomInt(1, 10));

// X2. A closure dressed up with a template, without `variant`.
Cmd.map(
  // @ts-expect-error X2
  Object.assign((n: number): C.Msg => ({ type: "Step", value: n }), { into: { type: "Step" } }),
  random.randomInt(1, 10),
);

// X3. A constructor whose value type is not the command's reply.
// @ts-expect-error X3
Cmd.map(C.KeyPressed, random.randomInt(1, 10));

// E1. The random adapter's handlers left out of the combined set.
// @ts-expect-error E1
run(app, { handlers: {}, sources: { ...keyboard.sources } });

// E2. The keyboard adapter's sources left out.
// @ts-expect-error E2
run(app, { handlers: { ...random.handlers }, sources: {} });

// E3. The parent forgets to handle the child's messages.
program({
  init: [{ counter: C.counter.init[0] }, Cmd.none],
  // @ts-expect-error E3
  update: (msg: P.Msg, model: P.Model) => {
    switch (msg.type) {
      case "Reset":
        return [model, Cmd.none];
    }
  },
  subscriptions: (_m: P.Model) => Sub.none,
});

// E4. The wrong tag: misspelt where the constructor is declared.
// @ts-expect-error E4
variant<P.Msg>()({ type: "Countr" });

// E4b. The wrong constructor at the map site: the child's own `Step`. Two
// errors: one on the map argument, one on `update`.
program({
  init: [{ counter: C.counter.init[0] }, Cmd.none],
  // @ts-expect-error E4b
  update: (msg: P.Msg, model: P.Model) => {
    if (msg.type === "Reset") return [model, Cmd.none];
    const [counter, cmd] = C.counter.update(msg.value, model.counter);
    // @ts-expect-error E4b
    return [{ counter }, Cmd.map(C.Step, cmd)];
  },
  subscriptions: (_m: P.Model) => Sub.none,
});

// E4c. The same mistake outside a program literal.
declare const childCmd: ReturnType<typeof C.counter.update>[1];
// @ts-expect-error E4c
Cmd.map(C.Step, childCmd);

// E5. The parent forgets to wrap at all.
program({
  init: [{ counter: C.counter.init[0] }, Cmd.none],
  // @ts-expect-error E5
  update: (msg: P.Msg, model: P.Model) => {
    if (msg.type === "Reset") return [model, Cmd.none];
    const [counter, cmd] = C.counter.update(msg.value, model.counter);
    return [{ counter }, cmd];
  },
  subscriptions: (_m: P.Model) => Sub.none,
});

// E6. A subscription returned where a command belongs.
program({
  init: [{ count: 0, step: 1 }, Cmd.none],
  // @ts-expect-error E6
  update: (_msg: C.Msg, model: C.Model) => [model, Sub.map(C.KeyPressed, keyboard.keydown())],
  subscriptions: (_m: C.Model) => Sub.none,
});

// H1. A hole, not a rejection: this compiles. A hand-built node is accepted
// as any command, so its template is unchecked and its request needs no
// handler. Closing it needs a required runtime brand on every node.
export const forged: Cmd<C.Msg> = { $: "map", into: { type: "Nope" }, of: { type: "x" } };
