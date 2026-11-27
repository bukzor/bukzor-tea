// Two adapters, standing in for @bukzor/tea-keyboard and a random-number
// adapter. Bodies are declared: this sketch checks types and routing only.
import { cmd, type Desc, type Handler, type Source, sub } from "./tea.ts";

export type Key = { code: string; ctrl: boolean; alt: boolean; shift: boolean; meta: boolean; repeat: boolean };
export interface KeydownSub extends Desc<Key> {
  readonly type: "keydown";
}
export const keydown = () => sub<KeydownSub>({ type: "keydown" });
export declare const keyboard: { readonly keydown: Source<KeydownSub, Key> };

export interface RandomInt extends Desc<number> {
  readonly type: "random/int";
  readonly min: number;
  readonly max: number;
}
export const randomInt = (min: number, max: number) => cmd<RandomInt>({ type: "random/int", min, max });
export declare const random: { readonly "random/int": Handler<RandomInt, number> };
