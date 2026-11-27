// Each @ts-expect-error marks a mistake the design must reject. The README
// quotes the message each one produces.
import { none, program, run, tag, type Cmd } from "./tea.ts";
import { app } from "./app.ts";
import * as Counter from "./counter.ts";
import * as Panel from "./panel.ts";
import * as keyboard from "./adapters/keyboard.ts";
import * as random from "./adapters/random.ts";
import { keydown } from "./adapters/keyboard.ts";

// E1. The random adapter's handlers left out of the combined set.
run(app, {
  // @ts-expect-error E1
  handlers: {},
  sources: { ...keyboard.sources },
});

// E2. The keyboard adapter's sources left out.
run(app, {
  handlers: { ...random.handlers },
  // @ts-expect-error E2
  sources: {},
});

// E3. The parent forgets to handle the child's messages.
program<Panel.Model, Panel.Msg>()({
  init: [{ counter: Counter.counter.init[0] }, none],
  // @ts-expect-error E3
  update: (msg, model) => {
    switch (msg.type) {
      case "Reset":
        return [model, none];
    }
  },
  subscriptions: () => none,
});

// E4. The parent wraps the child's command with the wrong tag.
program<Panel.Model, Panel.Msg>()({
  init: [{ counter: Counter.counter.init[0] }, none],
  // @ts-expect-error E4
  update: (msg, model) => {
    if (msg.type === "Reset") return [model, none];
    const [counter, cmd] = Counter.counter.update(msg.value, model.counter);
    return [{ counter }, tag("Countr", cmd)];
  },
  subscriptions: () => none,
});

// E5. The parent forgets to wrap at all.
program<Panel.Model, Panel.Msg>()({
  init: [{ counter: Counter.counter.init[0] }, none],
  // @ts-expect-error E5
  update: (msg, model) => {
    if (msg.type === "Reset") return [model, none];
    const [counter, cmd] = Counter.counter.update(msg.value, model.counter);
    return [{ counter }, cmd];
  },
  subscriptions: () => none,
});

// E6. A subscription returned where a command belongs.
program<Counter.Model, Counter.Msg>()({
  init: [{ count: 0, step: 1 }, none],
  // @ts-expect-error E6
  update: (_msg, model) => [model, tag("Key", keydown())],
  subscriptions: () => none,
});

// E7. Without the `program` helper, an unannotated update infers an array,
// not a tuple, and loses the leaf set.
function update(msg: Counter.Msg, model: Counter.Model) {
  return msg.type === "Step" ? [model, none] : [model, none];
}
// @ts-expect-error E7
const _e7: readonly [Counter.Model, Cmd<Counter.Msg, never>] = update(
  { type: "Step", value: 1 },
  { count: 0, step: 1 },
);
