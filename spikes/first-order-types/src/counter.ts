// Innermost program: arrow keys move the count by `step`; "R" asks for a new
// random step, which comes back as a "Step" message.
import { none, program, tag } from "./tea.ts";
import { keydown, type Key } from "./adapters/keyboard.ts";
import { randomInt } from "./adapters/random.ts";

export type Model = { readonly count: number; readonly step: number };
export type Msg =
  | { readonly type: "Key"; readonly value: Key }
  | { readonly type: "Step"; readonly value: number };

export const counter = program<Model, Msg>()({
  init: [{ count: 0, step: 1 }, none],
  update: (msg, model) => {
    switch (msg.type) {
      case "Key":
        switch (msg.value.code) {
          case "ArrowUp":
            return [{ ...model, count: model.count + model.step }, none];
          case "ArrowDown":
            return [{ ...model, count: model.count - model.step }, none];
          case "KeyR":
            return [model, tag("Step", randomInt(1, 10))];
          default:
            return [model, none];
        }
      case "Step":
        return [{ ...model, step: msg.value }, none];
    }
  },
  subscriptions: () => tag("Key", keydown()),
});
