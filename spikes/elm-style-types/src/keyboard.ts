// Adapter sketch (@bukzor/tea-keyboard). Only the descriptor constructor is
// new relative to Addendum A.2: it fixes the reply type to `Key`.
import { Sub, type Source } from "./tea.ts";

export type KeydownSub = { readonly type: "keydown" };
export type Key = {
  readonly code: string;
  readonly ctrl: boolean;
  readonly alt: boolean;
  readonly shift: boolean;
  readonly meta: boolean;
  readonly repeat: boolean;
};

export const onKeydown = <M>(toMsg: (key: Key) => M) =>
  Sub.of<KeydownSub, Key, M>({ type: "keydown" }, toMsg);

export const keydown: Source<KeydownSub, Key> = (_sub, reply) => {
  const on = (e: KeyboardEvent) =>
    reply({
      code: e.code,
      ctrl: e.ctrlKey,
      alt: e.altKey,
      shift: e.shiftKey,
      meta: e.metaKey,
      repeat: e.repeat,
    });
  addEventListener("keydown", on);
  return () => removeEventListener("keydown", on);
};
