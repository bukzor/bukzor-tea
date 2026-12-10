/**
 * The columns of a part's row, and the composite: the model in `../README.md`.
 *
 * A column is a function of a component, summed over the part's components, or of the whole part. Each stands in
 * for one quantity of the model and may be replaced by a better approximation alone. The retired Python scorer's
 * `columns.py` named them; `paths` has since departed from it, where the examples refuted it (`../test/examples/`).
 */

import { type ExpressionNode, type ParseNode, ParseNodeType } from '#pyright/parser/parseNodes';
import { OperatorType } from '#pyright/parser/tokenizerTypes';

import {
    type Component,
    type Reach,
    SYNTAX,
    type Unit,
    catcher,
    children,
    components,
    isName,
    isTarget,
    isOfSelf,
    mentions,
    ownNodes,
    roots,
    scopeNodes,
    statements,
} from './components';
import type { Part } from './part';
import { Poly } from './poly';

/** A part's score: each column's value, summed over its components where the column is per component, by the
 * column's name in `PER_COMPONENT` or `PER_PART`; and the composite. Each is a polynomial in the units (`./poly`); all
 * but `contract` are counts, so constants. */
export interface Row {
    readonly qualname: string;
    readonly columns: Readonly<Record<string, Poly>>;
    readonly score: Poly;
}

/**
 * The cases the component tells apart: its paths, counted acyclically.
 *
 * Branches in sequence that both continue multiply; an exit adds the paths that reach it (a `raise` caught at once is
 * none: `catcher`), an `assert` as
 * `if not test: raise`, and a statement the checker finds never completing (`reach`) as an exit of the paths that
 * would go on past it; an `if`, `match` or `try` adds its arms (a missing `else`, or no irrefutable case, is one arm
 * that continues; a case is reached by the paths on which its guard holds; a manager that swallows a `raise` is an
 * empty handler), and a `finally` follows every path of its
 * `try`, those that exit too; a loop is its body's cases, where a `continue` or `break` adds like an exit, the one
 * then continuing through the loop's `else` and the other past it (whether the loop runs at all is no case a reader
 * resolves); an `IfExp` adds its arms, as an `if`, and `and`/`or` the `IfExp`s they abbreviate; a test reaches each
 * arm by the paths on which it holds or fails (`truth`); a comprehension counts as the loops it abbreviates, so a
 * rewrite of one as the other keeps the count. A nested function, lambda or class is one path: its body is its own.
 */
export function paths(component: Component, reach: Reach = SYNTAX): number {
    const flow = block(component.map((unit) => unitFlow(unit, reach)));
    return flow.going[0] + flow.exiting[0];
}

/** What its cases may give besides their exits: summed over its paths, the attributes of `self` each path assigns,
 * the state it leaves for later calls. An attribute assigned by two statements on one path counts once: the path
 * leaves one value of it. */
export function selfWrites(component: Component, reach: Reach = SYNTAX): number {
    const flow = block(component.map((unit) => unitFlow(unit, reach)));
    return [...flow.going[1].values(), ...flow.exiting[1].values()].reduce((a, b) => a + b, 0);
}

/** Where it tells its inputs apart (calibration only): `if`, `IfExp`, `match` arms, handlers, comprehension
 * filters, `isinstance`. */
export function branches(component: Component): number {
    let count = 0;
    for (const node of nodesOf(component)) {
        switch (node.nodeType) {
            case ParseNodeType.If:
            case ParseNodeType.Ternary:
            case ParseNodeType.Case:
            case ParseNodeType.Except:
            case ParseNodeType.ComprehensionIf:
                count += 1;
                break;
            case ParseNodeType.Call:
                if (node.d.leftExpr.nodeType === ParseNodeType.Name && node.d.leftExpr.d.value === 'isinstance') {
                    count += 1;
                }
                break;
        }
    }
    return count;
}

/** Inputs it may tell apart without limit (calibration only): its mentions of `object`. */
export function objects(component: Component): number {
    let count = 0;
    for (const node of nodesOf(component)) {
        if (node.nodeType === ParseNodeType.Name && isName(node) && node.d.value === 'object') count += 1;
    }
    return count;
}

/** State it tells apart (calibration only): the attributes of `self` it reads. */
export function selfReads(component: Component): number {
    return attributesOfSelf(nodesOf(component), 'read').size;
}

/**
 * The interfaces a reader of the part must resolve: the package's definitions it names directly, once for each
 * component that names one. A component is read apart from the others, so a merge of parts that share nothing, or a
 * component moved whole, keeps the count, the signature's names included (`perComponent`).
 */
export function names(part: Part): number {
    return perComponent(part, part.references).reduce((sum, set) => sum + set.size, 0);
}

/** The lookups a reader of the part must resolve beyond the package's definitions (`Part.lookups`): a member outside
 * the package it names, a position in a value of a fixed-length tuple type. Counted as `names` counts. */
export function lookups(part: Part): number {
    return perComponent(part, part.lookups).reduce((sum, set) => sum + set.size, 0);
}

/** The facts its code leaves a reader to find elsewhere (UNTOLD, `../claims.md`): each place `Part.untold` holds. */
export function untold(part: Part): number {
    return part.untold?.length ?? 0;
}

/** The price of an untold fact, in names. More than a name's, the price of telling it, since what the code tells a
 * reader costs less than what the reader must trace (TRACING_COSTS, `../simpler.md`; TELL_WHERE_USED,
 * `../formalization.md`); the least whole price above it, a name to find where the fact is told and one to read it
 * there. */
export const UNTOLD_PRICE = 2;

/** What the interfaces it names fail to tell a reader (CONTRACT, `../claims.md`): each one's hidden contract
 * (`Part.contracts`), paid where `names` pays its 1, once for each component that names it. */
export function contract(part: Part): Poly {
    return perComponent(part, part.references)
        .flatMap((set) => [...set])
        .reduce((sum, name) => sum.plus(part.contracts?.get(name) ?? Poly.ZERO), Poly.ZERO);
}

/**
 * What `found` says the part's nodes resolve, for each component that resolves it. The signature's belong to
 * the components that use them: a parameter's annotation and default to each component that mentions the parameter;
 * the return annotation to each component that returns or yields, an element of a split tuple paying only its own
 * element's annotation (`returnHomes`); decorators and type parameters, which apply to the whole part, to each. What
 * no component uses counts on its own, as a component's: each unread parameter's, the return annotation where nothing
 * returns, and decorators and type parameters, once, where the body has no component.
 */
function perComponent(part: Part, found: ReadonlyMap<ParseNode, ReadonlySet<string>>): Set<string>[] {
    const all = components(part.node, part.reach);
    const home = new Map<ParseNode, readonly number[]>();
    all.forEach((component, i) => {
        for (const unit of component) for (const root of roots(unit)) home.set(root, [i]);
    });
    const resolved = all.map(() => new Set<string>());
    const own = () => [resolved.push(new Set()) - 1];
    const each = all.map((_, i) => i);
    for (const param of part.node.d.params) {
        const name = param.d.name?.d.value;
        if (name === undefined) continue;
        const using = each.filter((i) => mentions(all[i]!, name));
        home.set(param, using.length ? using : own());
    }
    const returnAnnotation = part.node.nodeType === ParseNodeType.Function ? part.node.d.returnAnnotation : undefined;
    if (returnAnnotation) {
        const homes = returnHomes(returnAnnotation, all);
        for (const [node, at] of homes) home.set(node, at);
        if (!homes.size) home.set(returnAnnotation, own());
    }
    const rest = each.length ? each : own();
    for (const [reference, what] of found) {
        let at: readonly number[] | undefined;
        for (let node: ParseNode | undefined = reference; node && node !== part.node; node = node.parent) {
            at = home.get(node);
            if (at !== undefined) break;
        }
        for (const i of at ?? rest) for (const one of what) resolved[i]!.add(one);
    }
    return resolved;
}

/**
 * Which components each part of the return annotation goes to; empty where no component returns or yields. An element
 * of a split tuple display pays its own element's annotation: of `tuple[A, B]`, `A` for the first and `B` for the
 * second; of `tuple[A, ...]`, `A` for each; a yielded element looks in the first argument (`Iterator[tuple[A, B]]`).
 * Any other annotation is paid whole by each element, as an outside container names nothing (`Sequence[A]` charges
 * each `A`), and so is every annotation by a component that returns or yields otherwise. What holds the elements'
 * annotations goes to every component that pays any of it.
 */
function returnHomes(annotation: ExpressionNode, all: readonly Component[]): Map<ParseNode, readonly number[]> {
    const whole = new Set<number>();
    const byElement = new Map<ParseNode, Set<number>>();
    all.forEach((component, i) => {
        for (const unit of component) {
            const element = unit.element && elementAnnotation(annotation, unit);
            if (element) byElement.set(element, (byElement.get(element) ?? new Set()).add(i));
            else if (unit.element || [...scopeNodes([unit.node])].some(isExit)) whole.add(i);
        }
    });
    const homes = new Map<ParseNode, readonly number[]>();
    const any = new Set([...whole, ...[...byElement.values()].flatMap((at) => [...at])]);
    if (!any.size) return homes;
    homes.set(annotation, [...any]);
    for (const [element, at] of byElement) homes.set(element, [...new Set([...at, ...whole])]);
    return homes;
}

/** Whether the node returns or yields. */
function isExit(node: ParseNode): boolean {
    return (
        node.nodeType === ParseNodeType.Return ||
        node.nodeType === ParseNodeType.Yield ||
        node.nodeType === ParseNodeType.YieldFrom
    );
}

/** The annotation of a split element's own element, where the return annotation spells a tuple; else undefined. */
function elementAnnotation(annotation: ExpressionNode, unit: Unit): ExpressionNode | undefined {
    const { element, node } = unit;
    if (!element || (node.nodeType !== ParseNodeType.Return && node.nodeType !== ParseNodeType.Yield)) return undefined;
    const tuple =
        node.nodeType === ParseNodeType.Yield
            ? annotation.nodeType === ParseNodeType.Index
                ? annotation.d.items[0]?.d.valueExpr
                : undefined
            : annotation;
    if (tuple?.nodeType !== ParseNodeType.Index || !isTupleName(tuple.d.leftExpr)) return undefined;
    const items = tuple.d.items.map((item) => item.d.valueExpr);
    if (items.length === 2 && items[1]!.nodeType === ParseNodeType.Ellipsis) return items[0];
    const display = node.d.expr;
    const length = display?.nodeType === ParseNodeType.Tuple ? display.d.items.length : undefined;
    return items.length === length ? items[element.position] : undefined;
}

/** Whether the expression spells `tuple` (or `typing.Tuple`). */
function isTupleName(expr: ExpressionNode): boolean {
    const name =
        expr.nodeType === ParseNodeType.Name
            ? expr.d.value
            : expr.nodeType === ParseNodeType.MemberAccess
              ? expr.d.member.d.value
              : undefined;
    return name === 'tuple' || name === 'Tuple';
}

/** The columns per component, by name. */
export const PER_COMPONENT: Readonly<Record<string, (component: Component, reach: Reach) => number>> = {
    paths,
    self_writes: selfWrites,
    branches,
    objects,
    self_reads: selfReads,
};

/** The columns per part, by name. */
export const PER_PART: Readonly<Record<string, (part: Part) => number>> = { names, lookups, untold };

/** Every column, and the composite: `paths + self_writes` summed over the components, plus `names`, `lookups`,
 * `untold` at `UNTOLD_PRICE` and `contract`. A count past `Number.MAX_SAFE_INTEGER` throws, rather than differ from the
 * Python's exact integers. */
export function row(part: Part): Row {
    const reach = part.reach ?? SYNTAX;
    const all = components(part.node, reach);
    const counts: Record<string, number> = {};
    for (const [name, column] of Object.entries(PER_COMPONENT)) {
        counts[name] = all.reduce((sum, component) => sum + column(component, reach), 0);
    }
    for (const [name, column] of Object.entries(PER_PART)) counts[name] = column(part);
    const count =
        all.reduce((sum, c) => sum + paths(c, reach) + selfWrites(c, reach), 0) +
        counts['names']! +
        counts['lookups']! +
        UNTOLD_PRICE * counts['untold']!;
    for (const value of [...Object.values(counts), count]) {
        if (!Number.isSafeInteger(value)) throw new RangeError(`${part.qualname}: ${value} is past exact arithmetic`);
    }
    const hidden = contract(part);
    const columns = {
        ...Object.fromEntries(Object.entries(counts).map(([k, v]) => [k, Poly.of(v)])),
        contract: hidden,
    };
    return { qualname: part.qualname, columns, score: Poly.of(count).plus(hidden) };
}

/** The component's own code: not the inside of a nested function or lambda, a part of its own. */
function nodesOf(component: Component): Iterable<ParseNode> {
    return ownNodes(component.flatMap(roots));
}

/** The attributes of `self` these nodes read, or those they assign (or delete). */
function attributesOfSelf(nodes: Iterable<ParseNode>, which: 'read' | 'written'): Set<string> {
    const found = new Set<string>();
    for (const node of nodes) {
        if (isOfSelf(node) && isTarget(node) === (which === 'written')) found.add(node.d.member.d.value);
    }
    return found;
}

/** Some paths: how many, and for each attribute of `self`, how many of them assign it. Paths in sequence multiply, a
 * pair assigning the attribute where either half does, and alternatives add, like a semiring. */
type Paths = readonly [number, ReadonlyMap<string, number>];

/** Paths through code, by where they go next: on past it, out of the part (`return`, `raise`), around the loop
 * body that holds it (`continue`), or out of that loop past its `else` (`break`). */
interface Flow {
    readonly going: Paths;
    readonly exiting: Paths;
    readonly continuing: Paths;
    readonly breaking: Paths;
}

/** Where a path may go other than on. */
const AWAY = ['exiting', 'continuing', 'breaking'] as const;

const COMPOUND: ReadonlySet<ParseNodeType> = new Set([
    ParseNodeType.If,
    ParseNodeType.While,
    ParseNodeType.For,
    ParseNodeType.Try,
    ParseNodeType.With,
    ParseNodeType.Match,
    ParseNodeType.Function,
    ParseNodeType.Class,
]);
const UNWRITTEN: ReadonlyMap<string, number> = new Map();
const NONE: Paths = [0, UNWRITTEN];
const THROUGH: Flow = only('going');

/** One path, to `where`. */
function only(where: keyof Flow): Flow {
    return { going: NONE, exiting: NONE, continuing: NONE, breaking: NONE, [where]: [1, UNWRITTEN] };
}

/** `count` paths, each going on. */
function ways(count: number): Flow {
    return { ...THROUGH, going: [count, UNWRITTEN] };
}

/** A flow going on as `going`, and away as `away` says of each way. */
function flow(going: Paths, away: (where: (typeof AWAY)[number]) => Paths): Flow {
    return { going, exiting: away('exiting'), continuing: away('continuing'), breaking: away('breaking') };
}

/** Each path of `first` then each of `second`: a pair assigns an attribute unless neither half does. */
function times(first: Paths, second: Paths): Paths {
    const [n1, w1] = first;
    const [n2, w2] = second;
    const writes = new Map<string, number>();
    for (const attribute of new Set([...w1.keys(), ...w2.keys()])) {
        const [a1, a2] = [w1.get(attribute) ?? 0, w2.get(attribute) ?? 0];
        writes.set(attribute, n1 * n2 - (n1 - a1) * (n2 - a2));
    }
    return [n1 * n2, writes];
}

function plus(...some: Paths[]): Paths {
    const writes = new Map<string, number>();
    for (const [, w] of some) for (const [attribute, a] of w) writes.set(attribute, (writes.get(attribute) ?? 0) + a);
    return [some.reduce((n, p) => n + p[0], 0), writes];
}

function then(first: Flow, second: Flow): Flow {
    return flow(times(first.going, second.going), (w) => plus(first[w], times(first.going, second[w])));
}

/** A `finally` after every path of its `try`: a path keeps where it was going where the `finally` goes on, and goes
 * where the `finally` sends it otherwise. */
function finallyAfter(tried: Flow, final: Flow): Flow {
    const all = plus(tried.going, ...AWAY.map((w) => tried[w]));
    return flow(times(tried.going, final.going), (w) => plus(times(tried[w], final.going), times(all, final[w])));
}

function either(...arms: Flow[]): Flow {
    return flow(plus(...arms.map((arm) => arm.going)), (w) => plus(...arms.map((arm) => arm[w])));
}

function block(flows: Flow[]): Flow {
    return flows.reduce(then, THROUGH);
}

function suiteFlow(stmts: ParseNode[], reach: Reach): Flow {
    return block(stmts.map((stmt) => statementFlow(stmt, header(stmt), reach)));
}

/** A unit's flow; an element of a split display stands as a `return` or `yield` of it alone. */
function unitFlow(unit: Unit, reach: Reach): Flow {
    return statementFlow(unit.node, unit.element ? [unit.element.expr] : header(unit.node), reach);
}

/** A statement's expressions outside the statements, cases and handlers it nests. A simple statement is its own
 * header: pyright has no node for an expression standing as a statement, where `ast` has `Expr`. */
function header(stmt: ParseNode): ParseNode[] {
    if (stmt.nodeType === ParseNodeType.Assert) return [];
    if (!COMPOUND.has(stmt.nodeType)) return [stmt];
    return children(stmt).filter(
        (c) =>
            c.nodeType !== ParseNodeType.Suite &&
            c.nodeType !== ParseNodeType.Case &&
            c.nodeType !== ParseNodeType.Except &&
            !(stmt.nodeType === ParseNodeType.If && (c === stmt.d.elseSuite || c === stmt.d.testExpr)),
    );
}

/** A statement's flow, each path multiplied by the paths through its header's expressions, and weighted by the
 * attributes of `self` its header assigns; where `reach` finds it never completing, the paths that would go on exit. */
function statementFlow(stmt: ParseNode, header: ParseNode[], reach: Reach): Flow {
    const factor = product(header.map(expression));
    const writes = new Map([...attributesOfSelf(scopeNodes(header), 'written')].map((a) => [a, factor] as const));
    const flow = then({ ...THROUGH, going: [factor, writes] }, arms(stmt, reach));
    return reach.ends(stmt) ? { ...flow, going: NONE, exiting: plus(flow.exiting, flow.going) } : flow;
}

/** The paths through an expression: an `IfExp` adds its arms, as do the `IfExp`s an `and` or `or` abbreviates
 * (`a or b` is `a if a else b`), and a comprehension counts as the loops it abbreviates. A lambda is one path. */
function expression(node: ParseNode): number {
    switch (node.nodeType) {
        case ParseNodeType.Lambda:
            return 1;
        case ParseNodeType.Ternary: {
            const [holds, fails] = truth(node.d.testExpr);
            return holds * expression(node.d.ifExpr) + fails * expression(node.d.elseExpr);
        }
        case ParseNodeType.BinaryOperation: {
            const [holds, fails] = truth(node.d.leftExpr);
            if (node.d.operator === OperatorType.Or) return holds + fails * expression(node.d.rightExpr);
            if (node.d.operator === OperatorType.And) return fails + holds * expression(node.d.rightExpr);
            return product(children(node).map(expression));
        }
        case ParseNodeType.Comprehension:
            return comprehension(node.d.expr, node.d.forIfNodes);
        default:
            return product(children(node).map(expression));
    }
}

/** An expression as a test: the paths on which it holds, and those on which it fails. `and`, `or` and `not` combine
 * their operands' as they short-circuit; any other expression holds or fails on each of its paths. */
function truth(node: ParseNode): readonly [number, number] {
    if (node.nodeType === ParseNodeType.UnaryOperation && node.d.operator === OperatorType.Not) {
        const [holds, fails] = truth(node.d.expr);
        return [fails, holds];
    }
    if (node.nodeType === ParseNodeType.BinaryOperation) {
        const [left, right] = [truth(node.d.leftExpr), truth(node.d.rightExpr)];
        if (node.d.operator === OperatorType.Or) return [left[0] + left[1] * right[0], left[1] * right[1]];
        if (node.d.operator === OperatorType.And) return [left[0] * right[0], left[1] + left[0] * right[1]];
    }
    if (node.nodeType === ParseNodeType.Ternary) {
        const [test, then, otherwise] = [truth(node.d.testExpr), truth(node.d.ifExpr), truth(node.d.elseExpr)];
        return [test[0] * then[0] + test[1] * otherwise[0], test[0] * then[1] + test[1] * otherwise[1]];
    }
    const count = expression(node);
    return [count, count];
}

/** As its nested loops: per generator, its body's cases; per filter, its body or the element skipped. */
function comprehension(element: ParseNode, forIfs: readonly ParseNode[]): number {
    let count = expression(element);
    for (const clause of [...forIfs].reverse()) {
        if (clause.nodeType === ParseNodeType.ComprehensionIf) {
            const [holds, fails] = truth(clause.d.testExpr);
            count = holds * count + fails;
        } else if (clause.nodeType === ParseNodeType.ComprehensionFor)
            count = expression(clause.d.iterableExpr) * count;
    }
    return count;
}

function product(counts: number[]): number {
    return counts.reduce((a, b) => a * b, 1);
}

function arms(stmt: ParseNode, reach: Reach): Flow {
    switch (stmt.nodeType) {
        case ParseNodeType.Return:
            return only('exiting');
        case ParseNodeType.Raise:
            // A raise caught is the way into its handler, which counts as its own arm.
            return catcher(stmt, reach) ? flow(NONE, () => NONE) : only('exiting');
        case ParseNodeType.Assert: {
            const [holds, fails] = truth(stmt.d.testExpr);
            const message = stmt.d.exceptionExpr ? expression(stmt.d.exceptionExpr) : 1;
            return { ...ways(holds), exiting: [fails * message, UNWRITTEN] };
        }
        case ParseNodeType.Continue:
            return only('continuing');
        case ParseNodeType.Break:
            return only('breaking');
        case ParseNodeType.If: {
            const orElse = stmt.d.elseSuite;
            const otherwise =
                orElse === undefined ? [] : orElse.nodeType === ParseNodeType.If ? [orElse] : statements(orElse);
            const [holds, fails] = truth(stmt.d.testExpr);
            return either(
                then(ways(holds), suiteFlow(statements(stmt.d.ifSuite), reach)),
                then(ways(fails), suiteFlow(otherwise, reach)),
            );
        }
        case ParseNodeType.Match: {
            const cases = stmt.d.cases.map((c) => {
                const body = suiteFlow(statements(c.d.suite), reach);
                return c.d.guardExpr ? then(ways(truth(c.d.guardExpr)[0]), body) : body;
            });
            // Irrefutable as PEP 634 has it, by the parser: a capture or wildcard, alone, in an or-pattern or under `as`.
            if (!stmt.d.cases.some((c) => c.d.isIrrefutable && !c.d.guardExpr)) cases.push(THROUGH);
            return either(...cases);
        }
        case ParseNodeType.Try: {
            const tried = either(
                suiteFlow(
                    [stmt.d.trySuite, stmt.d.elseSuite].flatMap((s) => (s ? statements(s) : [])),
                    reach,
                ),
                ...stmt.d.exceptClauses.map((handler) => suiteFlow(statements(handler.d.exceptSuite), reach)),
            );
            return stmt.d.finallySuite ? finallyAfter(tried, suiteFlow(statements(stmt.d.finallySuite), reach)) : tried;
        }
        case ParseNodeType.For:
        case ParseNodeType.While: {
            const body = suiteFlow(
                statements(stmt.nodeType === ParseNodeType.For ? stmt.d.forSuite : stmt.d.whileSuite),
                reach,
            );
            const around = flow(plus(body.going, body.continuing), (w) => (w === 'exiting' ? body.exiting : NONE));
            const ended = then(around, suiteFlow(stmt.d.elseSuite ? statements(stmt.d.elseSuite) : [], reach));
            return { ...ended, going: plus(ended.going, body.breaking) };
        }
        case ParseNodeType.With: {
            const suite = statements(stmt.d.suite);
            const swallowing = [...scopeNodes(suite)].some(
                (node) => node.nodeType === ParseNodeType.Raise && catcher(node, reach) === stmt,
            );
            return swallowing ? either(suiteFlow(suite, reach), THROUGH) : suiteFlow(suite, reach);
        }
        default:
            return THROUGH;
    }
}
