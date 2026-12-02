// The asker, which exercises commands, tags and replies: spec/ask/README.md.
import type { Msg, Program } from "./program.ts";

export type AskMsg = Msg<"/ask", number> | Msg<"/answer", number>;
export type View = { readonly total: number };

/** The state is the total of the answers. There is no level-input: `null`. */
export const ask: Program<number, AskMsg, null, readonly [], View> = {
  init: [0, [{ request: "hello", reply: null }]],
  update: (total, msg) => {
    switch (msg.route) {
      case "/ask":
        return [
          total,
          [
            { request: { double: msg.value }, reply: "/answer" },
            { request: { log: msg.value }, reply: null },
          ],
        ];
      case "/answer":
        return [total + msg.value, []];
    }
    return [total, []]; // the spec's totality, for data that is not an `AskMsg`
  },
  subscriptions: () => [],
  view: (total) => ({ total }),
};
