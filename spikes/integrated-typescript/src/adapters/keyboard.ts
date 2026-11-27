// Stands in for @bukzor/tea-keyboard (SPEC A.2). Tests substitute a fake source.
import { sub, type Desc } from "../tea.ts";

export type Key = {
  readonly code: string;
  readonly ctrl: boolean;
  readonly alt: boolean;
  readonly shift: boolean;
  readonly meta: boolean;
  readonly repeat: boolean;
};
export interface KeydownSub extends Desc<Key> {
  readonly type: "keydown";
}

export const keydown = () => sub<KeydownSub>({ type: "keydown" });
