// Adapter sketch (@bukzor/tea-random): a command with a reply.
import { Cmd, type Handler } from "./tea.ts";

export type RandomInt = { readonly type: "random/int"; readonly min: number; readonly max: number };

export const randomInt = <M>(min: number, max: number, toMsg: (n: number) => M) =>
  Cmd.of<RandomInt, number, M>({ type: "random/int", min, max }, toMsg);

export const randomIntHandler: Handler<RandomInt, number> = (cmd, reply) =>
  reply(cmd.min + Math.floor(Math.random() * (cmd.max - cmd.min + 1)));
