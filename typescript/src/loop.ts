// The loop: `start` and `step`, as spec/README.md states them under "The loop".
// It reads no clock, performs no command and draws nothing; see pump.ts.
import type { Data } from "./data.ts";
import type { Cmd, Msg, Program } from "./program.ts";

/**
 * What one call of `step` is given besides the level-input. The shape is the
 * trace's `edge_in`: a message from outside, the outcome of the command that
 * left with `tag`, or `null` when only the level-input is new.
 */
export type Arrival<M extends Msg = Msg> =
  | { readonly dispatch: M }
  | { readonly reply: { readonly tag: number; readonly value: Data } }
  | null;

/** A command as it leaves the loop. The shape is an item of the trace's `edge_out`. */
export type Sent = {
  readonly tag: number;
  readonly reply: string | null;
  readonly request: Data;
};

export type Output<Subs extends Data = Data, View extends Data = Data> = {
  readonly edgeOut: readonly Sent[];
  readonly subscriptions: Subs;
  readonly view: View;
};

export type Loop<State> = {
  readonly state: State;
  /** `init`'s commands, until the first step sends them. */
  readonly unsent: readonly Cmd[];
  /** How many commands have been sent. */
  readonly nextTag: number;
  /** Tag to reply route, for each command still owed an outcome. */
  readonly pending: ReadonlyMap<number, string>;
};

export function start<State, M extends Msg>(program: Pick<Program<State, M>, "init">): Loop<State> {
  const [state, unsent] = program.init;
  return { state, unsent, nextTag: 0, pending: new Map() };
}

export function step<State, M extends Msg, L extends Data, Subs extends Data, View extends Data>(
  program: Program<State, M, L, Subs, View>,
  loop: Loop<State>,
  arrival: Arrival<M>,
  level: L,
): [Loop<State>, Output<Subs, View>] {
  // 1. Resolve: the arrival becomes at most one message.
  const pending = new Map(loop.pending);
  let msg: M | null = null;
  if (arrival !== null && "dispatch" in arrival) {
    msg = arrival.dispatch;
  } else if (arrival !== null) {
    const { tag, value } = arrival.reply;
    const route = pending.get(tag);
    if (route !== undefined) {
      pending.delete(tag);
      // The route is one of M's, from a command's `reply`; the interpreter that
      // answered is trusted, like an adapter, to send that route's value.
      msg = { route, value } as M;
    } // else: a second reply, a reply to a command that wanted none, or an unknown tag
  }

  // 2. Update, only given a message.
  const [state, cmds] = msg === null ? [loop.state, []] : program.update(loop.state, msg, level);

  // 3. Send `init`'s leftover commands, then update's, each with the next tag.
  let nextTag = loop.nextTag;
  const edgeOut: Sent[] = [];
  for (const { request, reply } of [...loop.unsent, ...cmds]) {
    const tag = nextTag++;
    if (reply !== null) pending.set(tag, reply);
    edgeOut.push({ tag, reply, request });
  }

  // 4. View, from step 2's state and this call's level-input.
  const subscriptions = program.subscriptions(state, level);
  const view = program.view(state, level);
  return [{ state, unsent: [], nextTag, pending }, { edgeOut, subscriptions, view }];
}
