// Innermost program: arrow keys move the count by `step`; "R" asks the random
// adapter for a new step. Every function stored in a Cmd/Sub is a named,
// module-level constructor, so update's output compares by deepStrictEqual.
import { Cmd, program } from "./tea.ts";
import { onKeydown, type Key } from "./keyboard.ts";
import { randomInt } from "./random.ts";

export type Model = { readonly count: number; readonly step: number };
export type Msg =
  | { readonly type: "Key"; readonly key: Key }
  | { readonly type: "GotStep"; readonly step: number };

export const KeyPressed = (key: Key): Msg => ({ type: "Key", key });
export const GotStep = (step: number): Msg => ({ type: "GotStep", step });

export const counter = program({
  init: () => [{ count: 0, step: 1 }, Cmd.none],
  update: (msg: Msg, model: Model) => {
    switch (msg.type) {
      case "Key":
        switch (msg.key.code) {
          case "ArrowUp":
            return [{ ...model, count: model.count + model.step }, Cmd.none];
          case "ArrowDown":
            return [{ ...model, count: model.count - model.step }, Cmd.none];
          case "KeyR":
            return [model, randomInt(1, 5, GotStep)];
          default:
            return [model, Cmd.none];
        }
      case "GotStep":
        return [{ ...model, step: msg.step }, Cmd.none];
    }
  },
  subscriptions: (_model: Model) => onKeydown(KeyPressed),
});
