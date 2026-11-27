// Declared children over constructor tags, on the core's public surface only.
// A parent names its children once; this module derives the parent's message
// union and writes every route, as a constructor made per child (keyed by id
// where the child is one of a list). The parent's model is `{own, children}`,
// both visible and writable in its `update`.
import { Cmd, type Desc, type Program, Sub, variant } from "./tea.ts";

type AnyProgram = Program<any, any, any, any>;
type ModelOf<P> = P extends Program<infer M, any, any, any> ? M : never;
type MessageOf<P> = P extends Program<any, infer M, any, any> ? M : never;
type CmdLeafOf<P> = P extends Program<any, any, infer L, any> ? L : never;
type SubLeafOf<P> = P extends Program<any, any, any, infer L> ? L : never;

/** Children by id: which ids exist is a function of the parent's own state. */
export interface ById<P extends AnyProgram, Own> {
  readonly byId: P;
  readonly ids: (own: Own) => readonly string[];
}
export const byId = <P extends AnyProgram, Own>(
  program: P,
  ids: (own: Own) => readonly string[],
): ById<P, Own> => ({ byId: program, ids });

type Decl<Own> = AnyProgram | ById<AnyProgram, Own>;
type ProgramIn<D> = D extends ById<infer P, any> ? P : D;
type ChildModel<D> = D extends ById<infer P, any> ? Readonly<Record<string, ModelOf<P>>> : ModelOf<D>;

/** The parent's whole model: its own state, and each child's model under its name. */
export type Kept<Own, C> = {
  readonly own: Own;
  readonly children: { readonly [K in keyof C]: ChildModel<C[K]> };
};

/** Each child's messages, as the parent receives them: the constructor-tag envelope. */
export type ChildMsg<C> = {
  [K in keyof C & string]: C[K] extends ById<infer P, any>
    ? { readonly type: K; readonly id: string; readonly value: MessageOf<P> }
    : { readonly type: K; readonly value: MessageOf<C[K]> };
}[keyof C & string];

type ChildCL<C> = { [K in keyof C]: CmdLeafOf<ProgramIn<C[K]>> }[keyof C];
type ChildSL<C> = { [K in keyof C]: SubLeafOf<ProgramIn<C[K]>> }[keyof C];

/** A child may not be named like one of the parent's own messages. */
type NoClash<OwnMsg extends { readonly type: string }> = { readonly [K in OwnMsg["type"]]?: never };

export interface OwnPieces<Own, OwnMsg, C, CL extends Desc, SL extends Desc> {
  readonly init: readonly [Own, Cmd<OwnMsg, CL>];
  readonly update?: (msg: OwnMsg, model: Kept<Own, C>) => readonly [Kept<Own, C>, Cmd<OwnMsg, CL>];
  readonly subscriptions?: (model: Kept<Own, C>) => Sub<OwnMsg, SL>;
}

/** `parent<Own, OwnMsg>()({Left: counter, Right: counter})({init, update})`. */
export const parent =
  <Own, OwnMsg extends { readonly type: string } = never>() =>
  <const C extends Readonly<Record<string, Decl<Own>>> & NoClash<OwnMsg>>(children: C) =>
  <CL extends Desc = never, SL extends Desc = never>(
    own: OwnPieces<Own, OwnMsg, C, CL, SL>,
  ): Program<Kept<Own, C>, OwnMsg | ChildMsg<C>, CL | ChildCL<C>, SL | ChildSL<C>> =>
    compose(children as never, own as never) as never;

// ---- runtime: untyped, pure ------------------------------------------------

type U = any;
type KU = { own: U; children: Record<string, U> };
const isById = (d: unknown): d is ById<AnyProgram, unknown> =>
  typeof d === "object" && d !== null && "byId" in d;
// The route to a child: a constructor whose template names it, and its id if keyed.
const to = (type: string, id?: string): U =>
  variant<U>()((id === undefined ? { type } : { type, id }) as never);
// A batch that drops `none` and unwraps one, so a parent's value equals the hand-routed one.
const all = (cs: U[]): U => {
  const kept = cs.filter((c) => c !== Cmd.none);
  return kept.length === 0 ? Cmd.none : kept.length === 1 ? kept[0] : Cmd.batch(...kept);
};

function compose(children: Record<string, Decl<unknown>>, own: OwnPieces<U, U, U, U, U>): AnyProgram {
  const names = Object.keys(children);
  // Start keyed children the own state now lists; drop the others.
  const reconcile = (model: KU, cmds: U[]): KU => {
    let next = model.children;
    for (const name of names) {
      const d = children[name];
      if (!isById(d)) continue;
      const before: Record<string, U> = next[name] ?? {};
      const after: Record<string, U> = {};
      for (const id of d.ids(model.own)) {
        if (id in before) after[id] = before[id];
        else {
          after[id] = d.byId.init[0];
          cmds.push(Cmd.map(to(name, id), d.byId.init[1]));
        }
      }
      next = { ...next, [name]: after };
    }
    return { own: model.own, children: next };
  };
  const cmds0: U[] = [own.init[1]];
  const children0: Record<string, U> = {};
  for (const name of names) {
    const d = children[name]!;
    if (isById(d)) continue;
    children0[name] = d.init[0];
    cmds0.push(Cmd.map(to(name), d.init[1]));
  }
  const model0 = reconcile({ own: own.init[0], children: children0 }, cmds0);
  return {
    init: [model0, all(cmds0)],
    update: (msg: U, model: KU) => {
      const d = Object.hasOwn(children, msg.type) ? children[msg.type] : undefined;
      if (d === undefined) {
        const [next, c] = own.update!(msg, model);
        const cmds: U[] = [c];
        return [reconcile(next, cmds), all(cmds)];
      }
      if (isById(d)) {
        const rows = model.children[msg.type];
        if (!(msg.id in rows)) return [model, Cmd.none]; // a late message for a dropped row
        const [m, c] = d.byId.update(msg.value, rows[msg.id]);
        const next = { ...model.children, [msg.type]: { ...rows, [msg.id]: m } };
        return [{ own: model.own, children: next }, Cmd.map(to(msg.type, msg.id), c)];
      }
      const [m, c] = d.update(msg.value, model.children[msg.type]);
      const next = { ...model.children, [msg.type]: m };
      return [{ own: model.own, children: next }, Cmd.map(to(msg.type), c)];
    },
    subscriptions: (model: KU) =>
      all([
        own.subscriptions?.(model) ?? Sub.none,
        ...names.flatMap((name) => {
          const d = children[name]!;
          const m = model.children[name];
          return isById(d)
            ? Object.keys(m).map((id) => Sub.map(to(name, id), d.byId.subscriptions(m[id])))
            : [Sub.map(to(name), d.subscriptions(m))];
        }),
      ]),
  };
}
