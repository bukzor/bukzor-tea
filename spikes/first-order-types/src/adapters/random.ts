// A trivial reply-producing command: a random integer in [min, max].
import { cmd, type Desc, type Handler } from "../tea.ts";

export interface RandomInt extends Desc<number> {
  readonly type: "random/int";
  readonly min: number;
  readonly max: number;
}

export const randomInt = (min: number, max: number) =>
  cmd<RandomInt>({ type: "random/int", min, max });

export const handlers: {
  readonly "random/int": Handler<RandomInt, number>;
} = {
  "random/int": ({ min, max }, reply) =>
    reply(min + Math.floor(Math.random() * (max - min + 1))),
};
