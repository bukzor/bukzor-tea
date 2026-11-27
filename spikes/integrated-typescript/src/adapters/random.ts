// A reply-producing command: a random integer in [min, max].
import { cmd, type Desc, type Handler } from "../tea.ts";

export interface RandomInt extends Desc<number> {
  readonly type: "random/int";
  readonly min: number;
  readonly max: number;
}

export const randomInt = (min: number, max: number) => cmd<RandomInt>({ type: "random/int", min, max });

export const randomHandler: Handler<RandomInt, number> = ({ min, max }, reply) =>
  reply(min + Math.floor(Math.random() * (max - min + 1)));
export const random = { "random/int": randomHandler };
