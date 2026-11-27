import { cmd } from "./core.ts";

export type RandomInt = { type: "random/int"; min: number; max: number };
declare module "./core.ts" {
  interface Replies {
    "random/int": number;
  }
}
export const randomInt = (min: number, max: number) =>
  cmd({ type: "random/int", min, max } satisfies RandomInt);
