// Compile-time checks (T2, T3). Run by `tsc --noEmit`; the runtime part is a no-op.
import { test } from "node:test";
import { run, type Cmd, type Sub, type Eff, type Handlers, type Sources } from "../src/tea.ts";
import { app } from "../src/app.ts";
import { keydown, type KeydownSub, type Key } from "../src/keyboard.ts";
import { randomIntHandler, type RandomInt } from "../src/random.ts";

type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;
const assert = <T extends true>(_: T) => {};

// T3: the effect rows were inferred through two levels of map, no annotations.
type CE<P> = P extends { update: (...a: never[]) => readonly [unknown, Cmd<unknown, infer E extends Eff>] } ? E : never;
type SE<P> = P extends { subscriptions: (m: never) => Sub<unknown, infer E extends Eff> } ? E : never;
assert<Equal<CE<typeof app>, Eff<RandomInt, number>>>(true);
assert<Equal<SE<typeof app>, Eff<KeydownSub, Key>>>(true);

// F10: handler sets from several packages combine by object spread.
const keyboardSources = { keydown };
const randomHandlers = { "random/int": randomIntHandler };

test("types: complete handler set compiles", () => {
  const ok = () => run(app, { handlers: { ...randomHandlers }, sources: { ...keyboardSources } });
  void ok;
});

test("types: a missing handler or source is a compile error (T2)", () => {
  const missingHandler = () =>
    // @ts-expect-error -- random/int handler removed
    run(app, { handlers: {}, sources: keyboardSources });
  const missingSource = () =>
    // @ts-expect-error -- keydown source removed
    run(app, { handlers: randomHandlers, sources: {} });
  const wrongReply = () =>
    run(app, {
      // @ts-expect-error -- handler replies with the wrong type
      handlers: { "random/int": (_c: RandomInt, reply: (s: string) => void) => reply("x") },
      sources: keyboardSources,
    });
  void [missingHandler, missingSource, wrongReply];
  const h: Handlers<Eff<RandomInt, number>> = randomHandlers;
  const s: Sources<Eff<KeydownSub, Key>> = keyboardSources;
  void [h, s];
});
