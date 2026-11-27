// Stands in for @bukzor/tea-keyboard (SPEC A.2). The source body is declared:
// this spike checks types only.
import { sub, type Desc, type Source } from "../tea.ts";

export type Key = {
  code: string;
  ctrl: boolean;
  alt: boolean;
  shift: boolean;
  meta: boolean;
  repeat: boolean;
};
export interface KeydownSub extends Desc<Key> {
  readonly type: "keydown";
}

export const keydown = () => sub<KeydownSub>({ type: "keydown" });

export declare const sources: { readonly keydown: Source<KeydownSub, Key> };
