// Innermost program of acceptance program 1: arrow keys move the count by
// `step`; "R" asks for a random step, which comes back as a "Step" message.
// Shared by the hand-routed and the declared versions.
import { Cmd, Sub, program, variant } from "./tea.ts";
import { keydown, type Key } from "./adapters/keyboard.ts";
import { randomInt } from "./adapters/random.ts";

export type Model = { readonly count: number; readonly step: number };
export type Msg = { readonly type: "Key"; readonly value: Key } | { readonly type: "Step"; readonly value: number };

export const KeyPressed = variant<Msg>()({ type: "Key" });
export const Step = variant<Msg>()({ type: "Step" });

export const counter = program({
  init: [{ count: 0, step: 1 }, Cmd.none],
  update: (msg: Msg, model: Model) => {
    switch (msg.type) {
      case "Key":
        switch (msg.value.code) {
          case "ArrowUp":
            return [{ ...model, count: model.count + model.step }, Cmd.none];
          case "ArrowDown":
            return [{ ...model, count: model.count - model.step }, Cmd.none];
          case "KeyR":
            return [model, Cmd.map(Step, randomInt(1, 10))];
          default:
            return [model, Cmd.none];
        }
      case "Step":
        return [{ ...model, step: msg.value }, Cmd.none];
    }
  },
  subscriptions: (_model: Model) => Sub.map(KeyPressed, keydown()),
});
