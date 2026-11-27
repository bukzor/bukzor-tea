// The handler set is combined from two adapters (F10).
import { run } from "./tea.ts";
import { app } from "./app.ts";
import * as keyboard from "./adapters/keyboard.ts";
import * as random from "./adapters/random.ts";

export const handle = run(app, {
  handlers: { ...random.handlers },
  sources: { ...keyboard.sources },
});

handle.dispatch({
  type: "Panel",
  value: { type: "Counter", value: { type: "Step", value: 3 } },
});
