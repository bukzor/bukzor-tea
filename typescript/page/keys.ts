// my-own-shadertoy's pages/canvas/keys.ts, with `run(command)` given its body.
// The only new idea is the parameter `dispatch`: the key handler is handed the
// pump's way in, instead of reaching for state of its own.
import { type CanvasMsg, type Key, key } from "../src/canvas.ts";

type Command = Key | "noop";
const keymap: ReadonlyMap<string, { command: Command; description: string }> = new Map([
  [" ", { command: "toggle", description: "pause or run" }],
  ["r", { command: "resume", description: "run" }],
  [".", { command: "step", description: "one frame on, paused" }],
  ["?", { command: "help", description: "this help" }],
]);

function resolveKeyInput(keyInput: Pick<KeyboardEvent, "key">): Command {
  return keymap.get(keyInput.key)?.command ?? "noop";
}

/** The `keydown` listener, given the pump's `dispatch`. */
export function keyHandler(dispatch: (msg: CanvasMsg) => void) {
  const run = (command: Key) => dispatch(key(command));
  return function onKeyboardEvent(event: KeyboardEvent) {
    if (isEditable(event.target)) return;
    const command = resolveKeyInput(event);
    if (command === "noop") return;
    event.preventDefault();
    run(command);
  };
}

export const helpLines = (): string[] =>
  [...keymap].map(([k, { description }]) => `${k === " " ? "Space" : k}  ${description}`);

function isEditable(t: unknown) {
  return (
    t instanceof HTMLInputElement ||
    t instanceof HTMLTextAreaElement ||
    t instanceof HTMLSelectElement ||
    (t instanceof HTMLElement && t.isContentEditable)
  );
}
