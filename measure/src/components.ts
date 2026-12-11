/**
 * A function's or lambda's components: the pieces of its body that share no data.
 *
 * The body's units are its statements at the top level, save those that say nothing (a docstring, `pass`, `...`, a
 * nested `def` binding no local). A compound statement is one unit: its header governs all it nests. A returned tuple
 * display at the top level is split, each element a unit standing as a `return` of that element alone; so is a
 * yielded one, when every yield is a tuple display (else a yield is one output). A lambda's body is one unit, a
 * `return` of its expression.
 *
 * Two units are in one component when a chain of these joins them:
 *
 * - Data: they mention the same local, read or written. A local is a parameter, a name bound in the function's own
 *   scope (not in a comprehension's or a nested function's), or a local of the code around it that it captures. A
 *   nested function or lambda is a part of its own (`Part`): to the code around it, it mentions what it captures
 *   (`captured`), and a `def` binds its name as a local only where it captures something. One that captures nothing
 *   binds a constant, which joins nothing, as a global joins nothing, so it moves to module level unchanged.
 * - `self`: they mention the same attribute of `self`, read or written. `self.a` and `self.b` share nothing; a bare
 *   `self` is a local like any other.
 * - Governance: an earlier statement may leave the function (a `return`, `assert` or uncaught `raise` outside a
 *   nested function, or a statement the checker finds never completing: `Reach`), so whether the later one runs is the
 *   earlier one's condition.
 * - Output: they yield to the same output, the same element of a split yield. A return or raise needs no such rule:
 *   of two exits, the earlier governs the later.
 *
 * A call whose result is dropped is an output of its own, so a unit that mentions no local (`print("x")`) is a
 * component alone. A global, a builtin, or another definition of the package joins nothing: it is what the part
 * names, not data it carries.
 *
 * The model reads Python's syntax as `ast` gives it (`measure/scorer/components.py` is the reference), so the
 * helpers here read pyright's parse tree as `ast` would: `children` skips what `ast` does not parse, `isName` says
 * which name nodes `ast` shows as a name, and `isTarget` which are assigned.
 */

import * as AnalyzerNodeInfo from '#pyright/analyzer/analyzerNodeInfo';
import {
    type ExpressionNode,
    type FunctionNode,
    type LambdaNode,
    type MemberAccessNode,
    type NameNode,
    type ParseNode,
    ParseNodeType,
    type SuiteNode,
} from '#pyright/parser/parseNodes';
import { getChildNodes } from '#pyright/parser/parseTreeUtils';
import { KeywordType } from '#pyright/parser/tokenizerTypes';

import type { CheckedPackage } from './program';

/** One unit of a body: a top-level statement, or one element of a split tuple display. */
export interface Unit {
    /** The statement; for an element, the `return` or `yield` whose display it was split from. */
    readonly node: ParseNode;
    /** For an element of a split display: its position in the display, and its expression. */
    readonly element?: { readonly position: number; readonly expr: ExpressionNode };
}

/** A component's units in source order. */
export type Component = readonly Unit[];

/** What a part is: a function, method or lambda. */
export type Scope = FunctionNode | LambdaNode;

/** No identifier: a key no local can collide with. */
const GOVERNED = '<governed>';

/** What the checker says of a part's control flow, beyond its syntax. */
export interface Reach {
    /** Whether the checker finds `stmt` reached, and nothing that follows it reached from it, where syntax alone would
     * have it complete: a call that never returns, a loop never left. */
    ends(stmt: ParseNode): boolean;
    /** Whether the checker finds the manager of `with_` swallowing `raise`, which it holds. */
    swallows(raise: ParseNode, with_: ParseNode): boolean;
}

/** Syntax alone: only a `return`, `raise`, `continue` or `break` leaves a statement but by its end. */
export const SYNTAX: Reach = { ends: () => false, swallows: () => false };

/**
 * The checker's code flow in `checked`: a statement ends where the statement that would run after it (`successor`)
 * is unreachable from it, by `TypeEvaluator.isNodeReachable(node, sourceNode)`, which follows the binder's flow
 * graph and asks of each call whether it returns. The source is the flow node the binder sets before each statement
 * of a suite (`AnalyzerNodeInfo.getFlowNode`); a simple statement after the first of its line has none, and is
 * judged by syntax. A manager swallows a `raise` where what follows its `with` is reachable from the `raise`, which
 * never completes; this errs where a handler around the `with` leads back to it, in a loop.
 */
export function checkedReach(checked: CheckedPackage): Reach {
    const nodeInfo = AnalyzerNodeInfo.getInfoReader(checked.program);
    const { evaluator } = checked;
    /** The statement whose flow node stands before `stmt`: itself, or its line where it starts one (`a; b`). */
    const sourceOf = (stmt: ParseNode): ParseNode | undefined => {
        const holder = stmt.parent;
        if (holder?.nodeType !== ParseNodeType.Suite && holder?.nodeType !== ParseNodeType.StatementList)
            return undefined;
        if (AnalyzerNodeInfo.getFlowNode(stmt, nodeInfo)) return stmt;
        return holder.nodeType === ParseNodeType.StatementList && holder.d.statements[0] === stmt ? holder : undefined;
    };
    return {
        ends(stmt: ParseNode): boolean {
            const [source, next] = [sourceOf(stmt), successor(stmt)];
            return !!source && !!next && evaluator.isNodeReachable(source) && !evaluator.isNodeReachable(next, source);
        },
        swallows(raise: ParseNode, with_: ParseNode): boolean {
            const [source, next] = [sourceOf(raise), successor(with_)];
            return !!source && !!next && evaluator.isNodeReachable(next, source);
        },
    };
}

/** What catches `raise` at once, if anything: the nearest `try` holding it in its body with a handler (the checker,
 * too, has any handler catch any raise), or `with` whose manager `reach` finds swallowing it. */
export function catcher(raise: ParseNode, reach: Reach): ParseNode | undefined {
    for (let node = raise, holder = node.parent; holder; node = holder, holder = holder.parent) {
        switch (holder.nodeType) {
            case ParseNodeType.Try:
                if (node === holder.d.trySuite && holder.d.exceptClauses.length) return holder;
                break;
            case ParseNodeType.With:
                if (reach.swallows(raise, holder)) return holder;
                break;
            case ParseNodeType.Function:
            case ParseNodeType.Lambda:
            case ParseNodeType.Class:
                return undefined;
        }
    }
    return undefined;
}

/** The statement that runs next once `stmt` completes, by syntax: the next of its suite, else what runs after the
 * statement that holds it; after a loop's body, the body's first, as the loop goes around. None at the end of the
 * function. */
function successor(stmt: ParseNode): ParseNode | undefined {
    const first = (suite: SuiteNode | undefined) => suite?.d.statements[0];
    for (let node = stmt; ;) {
        const holder = node.parent;
        switch (holder?.nodeType) {
            case ParseNodeType.Suite:
            case ParseNodeType.StatementList: {
                const next = holder.d.statements[(holder.d.statements as readonly ParseNode[]).indexOf(node) + 1];
                if (next) return next;
                break;
            }
            case ParseNodeType.For:
                if (node === holder.d.forSuite) return first(holder.d.forSuite);
                break;
            case ParseNodeType.While:
                if (node === holder.d.whileSuite) return first(holder.d.whileSuite);
                break;
            case ParseNodeType.Try: {
                const next =
                    (node === holder.d.trySuite ? first(holder.d.elseSuite) : undefined) ??
                    (node !== holder.d.finallySuite ? first(holder.d.finallySuite) : undefined);
                if (next) return next;
                break;
            }
            case ParseNodeType.If:
            case ParseNodeType.With:
            case ParseNodeType.Match:
            case ParseNodeType.Case:
            case ParseNodeType.Except:
                break;
            default:
                return undefined;
        }
        node = holder;
    }
}

/** The components of `scope`'s body, ordered by their first unit, the checker's `reach` judging which statements
 * may leave it. */
export function components(scope: Scope, reach: Reach = SYNTAX): Component[] {
    const local = locals(scope);
    const body = bodyOf(scope);
    const split = yieldsSplit(body);
    const root: number[] = [];
    const owner = new Map<string, number>();
    const units: Unit[] = [];
    const find = (i: number): number => {
        while (root[i] !== i) i = root[i]!;
        return i;
    };
    let governed = false;
    for (const stmt of body) {
        for (const unit of unitsOf(stmt, split, local)) {
            const i = units.push(unit) - 1;
            root[i] = i;
            const unitKeys = keys(unit, local, split);
            if (governed) unitKeys.add(GOVERNED);
            for (const key of unitKeys) {
                if (!owner.has(key)) owner.set(key, i);
                root[find(i)] = find(owner.get(key)!);
            }
        }
        governed ||= mayLeave(stmt, reach);
        if (governed && units.length && !owner.has(GOVERNED)) owner.set(GOVERNED, units.length - 1);
    }
    const grouped = new Map<number, Unit[]>();
    units.forEach((unit, i) => {
        const group = grouped.get(find(i));
        if (group) group.push(unit);
        else grouped.set(find(i), [unit]);
    });
    return [...grouped.values()];
}

/** A function's statements, or a lambda's expression. */
function bodyOf(scope: Scope): ParseNode[] {
    return scope.nodeType === ParseNodeType.Lambda ? [scope.d.expr] : statements(scope.d.suite);
}

/** A suite's statements, those sharing a line (`a; b`) apart, as `ast` has them. */
export function statements(suite: SuiteNode): ParseNode[] {
    return suite.d.statements.flatMap((s) => (s.nodeType === ParseNodeType.StatementList ? s.d.statements : [s]));
}

/** A node's children as `ast` has them: no string's annotation, no type comment (`ast.parse` parses neither). */
export function children(node: ParseNode): ParseNode[] {
    const skipped: (ParseNode | undefined)[] = [];
    if (node.nodeType === ParseNodeType.Assignment) skipped.push(node.d.annotationComment);
    if (node.nodeType === ParseNodeType.Function) skipped.push(node.d.funcAnnotationComment);
    if (node.nodeType === ParseNodeType.Parameter) skipped.push(node.d.annotationComment);
    return getChildNodes(node, () => undefined).filter((c): c is ParseNode => !!c && !skipped.includes(c));
}

/** `nodes` and their descendants, as `ast.walk`, save the inside of a nested function or lambda: a part's own code. */
export function* ownNodes(nodes: Iterable<ParseNode>): Generator<ParseNode> {
    const todo = [...nodes];
    for (let node = todo.pop(); node; node = todo.pop()) {
        yield node;
        if (node.nodeType !== ParseNodeType.Function && node.nodeType !== ParseNodeType.Lambda) {
            todo.push(...children(node));
        }
    }
}

/** `nodes` and their descendants, save the insides of a nested scope (function, lambda, class, comprehension). */
export function* scopeNodes(nodes: Iterable<ParseNode>): Generator<ParseNode> {
    const todo = [...nodes];
    for (let node = todo.pop(); node; node = todo.pop()) {
        yield node;
        switch (node.nodeType) {
            case ParseNodeType.Function:
            case ParseNodeType.Lambda:
            case ParseNodeType.Class:
            case ParseNodeType.Comprehension:
                break;
            default:
                todo.push(...children(node));
        }
    }
}

/** What a unit is, as nodes to walk: the statement, or the element. */
export function roots(unit: Unit): ParseNode[] {
    return [unit.element?.expr ?? unit.node];
}

/** Whether `ast` shows this name node as an `ast.Name`; else it is an attribute, a keyword, or a name `ast` keeps
 * as a string (a definition's, a parameter's, an import's, a pattern's capture). */
export function isName(node: NameNode): boolean {
    const parent = node.parent;
    switch (parent?.nodeType) {
        case ParseNodeType.MemberAccess:
            return parent.d.member !== node;
        case ParseNodeType.Function:
        case ParseNodeType.Class:
        case ParseNodeType.Parameter:
        case ParseNodeType.TypeParameter:
        case ParseNodeType.Argument:
        case ParseNodeType.Except:
        case ParseNodeType.PatternClassArgument:
            return parent.d.name !== node;
        case ParseNodeType.PatternAs:
            return parent.d.target !== node;
        case ParseNodeType.ImportAs:
        case ParseNodeType.ImportFromAs:
        case ParseNodeType.ModuleName:
        case ParseNodeType.Global:
        case ParseNodeType.Nonlocal:
        case ParseNodeType.PatternCapture:
        case ParseNodeType.PatternMappingExpandEntry:
            return false;
        default:
            return true;
    }
}

/** Whether a name or attribute is assigned or deleted here (`ast`'s `Store` or `Del`), not read. */
export function isTarget(node: NameNode | MemberAccessNode): boolean {
    let child: ParseNode = node;
    let parent = node.parent;
    while (
        parent?.nodeType === ParseNodeType.Tuple ||
        parent?.nodeType === ParseNodeType.List ||
        parent?.nodeType === ParseNodeType.Unpack
    ) {
        child = parent;
        parent = parent.parent;
    }
    switch (parent?.nodeType) {
        case ParseNodeType.Assignment:
        case ParseNodeType.AugmentedAssignment:
            return parent.d.leftExpr === child;
        case ParseNodeType.TypeAnnotation:
            return parent.d.valueExpr === child;
        case ParseNodeType.Del:
            return true;
        case ParseNodeType.For:
        case ParseNodeType.ComprehensionFor:
            return parent.d.targetExpr === child;
        case ParseNodeType.WithItem:
            return parent.d.target === child;
        case ParseNodeType.AssignmentExpression:
        case ParseNodeType.TypeAlias:
            return parent.d.name === child;
        default:
            return false;
    }
}

/** Whether this node is `self.<attribute>`. */
export function isOfSelf(node: ParseNode): node is MemberAccessNode {
    return (
        node.nodeType === ParseNodeType.MemberAccess &&
        node.d.leftExpr.nodeType === ParseNodeType.Name &&
        node.d.leftExpr.d.value === 'self'
    );
}

/** What `scope` binds in its own scope: its parameters and what its statements bind, a name declared `global` or
 * `nonlocal` aside; `defs` are its nested functions, whose names it binds too. */
function bindings(scope: Scope): { readonly names: ReadonlySet<string>; readonly defs: readonly FunctionNode[] } {
    const names = new Set<string>();
    const declared = new Set<string>();
    const defs: FunctionNode[] = [];
    for (const param of scope.d.params) if (param.d.name) names.add(param.d.name.d.value);
    for (const node of scopeNodes(bodyOf(scope))) {
        switch (node.nodeType) {
            case ParseNodeType.Name:
                if (isName(node) && isTarget(node)) names.add(node.d.value);
                break;
            case ParseNodeType.Function:
                defs.push(node);
                break;
            case ParseNodeType.Class:
                names.add(node.d.name.d.value);
                break;
            case ParseNodeType.Except:
                if (node.d.name) names.add(node.d.name.d.value);
                break;
            case ParseNodeType.ImportFromAs:
                names.add((node.d.alias ?? node.d.name).d.value);
                break;
            case ParseNodeType.PatternAs:
            case ParseNodeType.PatternMappingExpandEntry:
                if (node.d.target) names.add(node.d.target.d.value);
                break;
            case ParseNodeType.PatternCapture:
                if (!node.d.isWildcard) names.add(node.d.target.d.value);
                break;
            case ParseNodeType.ImportAs:
                names.add((node.d.alias ?? node.d.module.d.nameParts[0])?.d.value ?? '');
                break;
            case ParseNodeType.Global:
            case ParseNodeType.Nonlocal:
                for (const target of node.d.targets) declared.add(target.d.value);
                break;
        }
    }
    return {
        names: new Set([...names].filter((name) => !declared.has(name))),
        defs: defs.filter((def) => !declared.has(def.d.name.d.value)),
    };
}

const LOCALS = new WeakMap<Scope, ReadonlySet<string>>();

/** `scope`'s locals: what it binds, save the name of a nested function that captures nothing, which binds a constant;
 * and what it captures of the locals of the function or lambda around it. */
function locals(scope: Scope): ReadonlySet<string> {
    const known = LOCALS.get(scope);
    if (known) return known;
    const { names, defs } = bindings(scope);
    const local = new Set(names);
    for (let around = scope.parent; around; around = around.parent) {
        if (around.nodeType === ParseNodeType.Function || around.nodeType === ParseNodeType.Lambda) {
            for (const key of captured(scope, locals(around))) local.add(baseOf(key));
            break;
        }
    }
    for (let more = true; more;) {
        more = false;
        for (const def of defs) {
            if (local.has(def.d.name.d.value) || !captured(def, local).size) continue;
            local.add(def.d.name.d.value);
            more = true;
        }
    }
    LOCALS.set(scope, local);
    return local;
}

/** The local a key of `mentioned` reads: `self` for `self.<attribute>`. */
function baseOf(key: string): string {
    return key.startsWith('self.') ? 'self' : key;
}

/** What `nodes` mention, read or written, as a part's own code: `self.<attribute>` for each attribute of `self`, each
 * other name by itself, and for a nested function or lambda what it mentions of the code around it (`free`). */
function mentioned(nodes: Iterable<ParseNode>): Set<string> {
    const found = new Set<string>();
    const selves = new Set<ParseNode>();
    const all = [...ownNodes(nodes)];
    for (const node of all) {
        if (isOfSelf(node)) {
            found.add(`self.${node.d.member.d.value}`);
            selves.add(node.d.leftExpr);
        }
    }
    for (const node of all) {
        if (node.nodeType === ParseNodeType.Name && isName(node) && !selves.has(node)) found.add(node.d.value);
        if (node.nodeType === ParseNodeType.Function || node.nodeType === ParseNodeType.Lambda) {
            for (const key of free(node)) found.add(key);
        }
    }
    return found;
}

const FREE = new WeakMap<Scope, ReadonlySet<string>>();

/** What `scope` mentions of the code around it: all its decorators, defaults and annotations mention, which run
 * there, and what its body mentions but does not bind. */
function free(scope: Scope): ReadonlySet<string> {
    const known = FREE.get(scope);
    if (known) return known;
    const { names, defs } = bindings(scope);
    const bound = new Set([...names, ...defs.map((def) => def.d.name.d.value)]);
    const params = scope.d.params.flatMap((p) => [p.d.annotation, p.d.defaultValue]);
    const around: (ParseNode | undefined)[] =
        scope.nodeType === ParseNodeType.Lambda
            ? params
            : [...scope.d.decorators, scope.d.typeParams, ...params, scope.d.returnAnnotation];
    const found = mentioned(around.filter((node): node is ParseNode => !!node));
    for (const key of mentioned(bodyOf(scope))) if (!bound.has(baseOf(key))) found.add(key);
    FREE.set(scope, found);
    return found;
}

/** What a nested function or lambda captures of `local`, the locals of the code around it, as `mentioned` has it. */
function captured(scope: Scope, local: ReadonlySet<string>): Set<string> {
    return new Set([...free(scope)].filter((key) => local.has(baseOf(key))));
}

/** Whether the component mentions the local `name`, read or written, itself, by an attribute (`self.x` mentions
 * `self`) or by a nested function's capture. */
export function mentions(component: Component, name: string): boolean {
    return component.some((unit) => [...mentioned(roots(unit))].some((key) => baseOf(key) === name));
}

/** The elements of a tuple display, or undefined if `node` is no display. */
function display(node: ExpressionNode | undefined): readonly ExpressionNode[] | undefined {
    return node?.nodeType === ParseNodeType.Tuple && !node.d.items.some((e) => e.nodeType === ParseNodeType.Unpack)
        ? node.d.items
        : undefined;
}

function yieldsSplit(body: readonly ParseNode[]): boolean {
    for (const node of scopeNodes(body)) {
        if (node.nodeType === ParseNodeType.YieldFrom) return false;
        if (node.nodeType === ParseNodeType.Yield && !display(node.d.expr)) return false;
    }
    return true;
}

/** Whether a statement says nothing: `pass`, or a constant alone (a docstring, `...`). */
function saysNothing(stmt: ParseNode): boolean {
    switch (stmt.nodeType) {
        case ParseNodeType.Pass:
        case ParseNodeType.Number:
        case ParseNodeType.Ellipsis:
            return true;
        case ParseNodeType.Constant:
            return stmt.d.constType !== KeywordType.Debug;
        case ParseNodeType.StringList:
            return stmt.d.strings.every((s) => s.nodeType === ParseNodeType.String);
        default:
            return false;
    }
}

function unitsOf(stmt: ParseNode, split: boolean, local: ReadonlySet<string>): Unit[] {
    const isLambdaBody = stmt.parent?.nodeType === ParseNodeType.Lambda;
    if (!isLambdaBody && saysNothing(stmt)) return [];
    if (stmt.nodeType === ParseNodeType.Function && !local.has(stmt.d.name.d.value)) return [];
    const elements = isLambdaBody
        ? display(stmt as ExpressionNode)
        : stmt.nodeType === ParseNodeType.Return || (split && stmt.nodeType === ParseNodeType.Yield)
          ? display(stmt.d.expr)
          : undefined;
    return elements
        ? elements.map((expr, position) => ({ node: stmt, element: { position, expr } }))
        : [{ node: stmt }];
}

/** What `unit` shares with any other unit that has one of the same keys: what it mentions of `local` and of `self`,
 * the names its nested functions bind among `local`, and its outputs. */
function keys(unit: Unit, local: ReadonlySet<string>, split: boolean): Set<string> {
    const found = new Set([...mentioned(roots(unit))].filter((key) => key.startsWith('self.') || local.has(key)));
    for (const node of scopeNodes(roots(unit))) {
        if (node.nodeType === ParseNodeType.Function && local.has(node.d.name.d.value)) found.add(node.d.name.d.value);
    }
    const position = unit.element?.position;
    const yields = [...scopeNodes(roots(unit))];
    if (unit.element && unit.node.nodeType === ParseNodeType.Yield) yields.push(unit.node);
    for (const node of yields) {
        if (node.nodeType === ParseNodeType.Yield && split) {
            if (position !== undefined) found.add(`yield[${position}]`);
            else (display(node.d.expr) ?? []).forEach((_, i) => found.add(`yield[${i}]`));
        } else if (node.nodeType === ParseNodeType.Yield || node.nodeType === ParseNodeType.YieldFrom) {
            found.add('yield');
        }
    }
    return found;
}

function mayLeave(stmt: ParseNode, reach: Reach): boolean {
    for (const node of scopeNodes([stmt])) {
        switch (node.nodeType) {
            case ParseNodeType.Return:
            case ParseNodeType.Assert:
                return true;
            case ParseNodeType.Raise:
                if (!catcher(node, reach)) return true;
        }
        if (reach.ends(node)) return true;
    }
    return false;
}
