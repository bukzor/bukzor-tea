// Stands in for @bukzor/tea-keyboard (SPEC A.2).
import { Sub, type Source } from "../tea.ts";

export type Key = {
  code: string;
  ctrl: boolean;
  alt: boolean;
  shift: boolean;
  meta: boolean;
  repeat: boolean;
};
export type KeydownSub = { readonly type: "keydown" };

export const keydown = () => Sub.of<KeydownSub, Key>({ type: "keydown" });

type KeyboardEventLike = Event & {
  code: string; ctrlKey: boolean; altKey: boolean; shiftKey: boolean; metaKey: boolean; repeat: boolean;
};

// Browser only; tests substitute a fake source.
export const keydownSource: Source<KeydownSub, Key> = (_sub, reply) => {
  const target = globalThis as unknown as EventTarget;
  const on = (ev: Event) => {
    const e = ev as KeyboardEventLike;
    reply({ code: e.code, ctrl: e.ctrlKey, alt: e.altKey, shift: e.shiftKey, meta: e.metaKey, repeat: e.repeat });
  };
  target.addEventListener("keydown", on);
  return () => target.removeEventListener("keydown", on);
};
export const sources = { keydown: keydownSource };
