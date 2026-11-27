// Declared routing, ported from effect-tea's idea without Effect and without
// the library keeping child state out of sight. A parent names its children
// once; the core derives the parent's message union and does every `wrap`
// itself. The envelope on the wire is the same `{type, id?, value}` that the
// first-order design's `wrap` makes: only who writes it changes.
import {
  type AnyProgram,
  batch,
  type CmdLeafOf,
  type Cmd,
  type Desc,
  type MessageOf,
  type ModelOf,
  type Program,
  type Sub,
  type SubLeafOf,
  wrap,
} from "./tea.ts";

/** Children by id: which ids are there is a function of the parent's own state. */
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

type ChildModel<D> = D extends ById<infer P, any>
  ? Readonly<Record<string, ModelOf<P>>>
  : ModelOf<D>;

/** The parent's whole model: its own state, and each child's model under its name. */
export type Kept<Own, C> = {
  readonly own: Own;
  readonly children: { readonly [K in keyof C]: ChildModel<C[K]> };
};

/** Each child's messages, as the parent receives them. */
export type ChildMsg<C> = {
  [K in keyof C & string]: C[K] extends ById<infer P, any>
    ? { readonly type: K; readonly id: string; readonly value: MessageOf<P> }
    : { readonly type: K; readonly value: MessageOf<C[K]> };
}[keyof C & string];

type ChildCL<C> = { [K in keyof C]: CmdLeafOf<ProgramIn<C[K]>> }[keyof C];
type ChildSL<C> = { [K in keyof C]: SubLeafOf<ProgramIn<C[K]>> }[keyof C];

/** The parent's own pieces. `update` sees and returns the whole model, so it can reset a child (F11). */
export interface OwnPieces<Own, OwnMsg, C, CL extends Desc, SL extends Desc> {
  readonly init: readonly [Own, Cmd<OwnMsg, CL>];
  readonly update?: (msg: OwnMsg, model: Kept<Own, C>) => readonly [Kept<Own, C>, Cmd<OwnMsg, CL>];
  readonly subscriptions?: (model: Kept<Own, C>) => Sub<OwnMsg, SL>;
}

/** `parent<Own, OwnMsg>()({Left: counter, Right: counter})({init, update})`. */
export const parent =
  <Own, OwnMsg extends { readonly type: string } = never>() =>
  <const C extends Readonly<Record<string, Decl<Own>>>>(children: C) =>
  <CL extends Desc = never, SL extends Desc = never>(
    own: OwnPieces<Own, OwnMsg, C, CL, SL>,
  ): Program<Kept<Own, C>, OwnMsg | ChildMsg<C>, CL | ChildCL<C>, SL | ChildSL<C>> =>
    compose(children as never, own as never) as never;

// ---- runtime: untyped, small, pure ----------------------------------------

type U = any;
type KU = { own: U; children: Record<string, U> };
const all = (cmds: U[]): U => (batch as U)(...cmds);
const isById = (d: unknown): d is ById<AnyProgram, unknown> =>
  typeof d === "object" && d !== null && "byId" in d;

function compose(children: Record<string, Decl<unknown>>, own: OwnPieces<U, U, U, U, U>): AnyProgram {
  const names = Object.keys(children);
  // Start children by id that the own state now lists, and drop the others.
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
          const [m0, c0] = d.byId.init;
          after[id] = m0;
          cmds.push(wrap({ type: name, id }, c0));
        }
      }
      next = { ...next, [name]: after };
    }
    return { own: model.own, children: next };
  };
  const cmds0: U[] = [own.init[1]];
  const children0: Record<string, U> = {};
  for (const name of names) {
    const d = children[name];
    if (isById(d)) continue;
    children0[name] = d!.init[0];
    cmds0.push(wrap({ type: name }, d!.init[1]));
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
        if (!(msg.id in rows)) return [model, all([])]; // a late message for a dropped row
        const [m, c] = d.byId.update(msg.value, rows[msg.id]);
        const next = { ...model.children, [msg.type]: { ...rows, [msg.id]: m } };
        return [{ own: model.own, children: next }, wrap({ type: msg.type, id: msg.id }, c)];
      }
      const [m, c] = d.update(msg.value, model.children[msg.type]);
      return [{ own: model.own, children: { ...model.children, [msg.type]: m } }, wrap({ type: msg.type }, c)];
    },
    subscriptions: (model: KU) =>
      all([
        own.subscriptions?.(model) ?? all([]),
        ...names.flatMap((name) => {
          const d = children[name]!;
          const m = model.children[name];
          return isById(d)
            ? Object.keys(m).map((id) => wrap({ type: name, id }, d.byId.subscriptions(m[id])))
            : [wrap({ type: name }, d.subscriptions(m))];
        }),
      ]),
  };
}
