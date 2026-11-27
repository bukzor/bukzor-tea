// Copied beside elm-style-types/src (see README) to get that design's errors
// for the same mistakes, under this spike's compiler and flags.
import { Cmd, Sub, program } from "./tea.ts";
import * as C from "./counter.ts";
import * as P from "./pair.ts";

// E3. The parent forgets the child's messages.
program({
  init: () => [{ left: C.counter.init()[0], right: C.counter.init()[0] }, Cmd.none],
  update: (msg: P.Msg, model: P.Model) => {
    switch (msg.type) {
      case "Left":
        return [model, Cmd.none];
    }
  },
  subscriptions: (_m: P.Model) => Sub.none,
});

// E4. The wrong tag: misspelt in the hand-written constructor.
export const Lfet = (msg: C.Msg): P.Msg => ({ type: "Lfet", msg });

// E4b. The wrong mapper: the child's own constructor.
program({
  init: () => [{ left: C.counter.init()[0], right: C.counter.init()[0] }, Cmd.none],
  update: (msg: P.Msg, model: P.Model) => {
    const [left, cmd] = C.counter.update(msg.msg, model.left);
    return [{ ...model, left }, Cmd.map(C.GotStep, cmd)];
  },
  subscriptions: (_m: P.Model) => Sub.none,
});

// E5. The parent forgets to wrap.
program({
  init: () => [{ left: C.counter.init()[0], right: C.counter.init()[0] }, Cmd.none],
  update: (msg: P.Msg, model: P.Model) => {
    const [left, cmd] = C.counter.update(msg.msg, model.left);
    return [{ ...model, left }, cmd];
  },
  subscriptions: (_m: P.Model) => Sub.none,
});
