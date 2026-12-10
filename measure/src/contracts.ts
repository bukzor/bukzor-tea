/**
 * Each interface's hidden contract (CONTRACT in `../claims.md`): per parameter, log2 |declared| − log2 |accepted|, what
 * its type fails to tell a reader, paid by each part that names the interface.
 */

import type { TypeEvaluator } from '#pyright/analyzer/typeEvaluatorTypes';
import { isNoneInstance } from '#pyright/analyzer/typeUtils';
import { type ClassType, isClassInstance } from '#pyright/analyzer/types';
import {
    type ExpressionNode,
    type FunctionNode,
    type ParseNode,
    ParseNodeType,
    type PatternAtomNode,
} from '#pyright/parser/parseNodes';
import { OperatorType } from '#pyright/parser/tokenizerTypes';

import { type Scope, isTarget, ownNodes, statements } from './components';
import { Poly } from './poly';
import { cap, width } from './widths';

/**
 * The hidden contract of each function of `scopes` that has one, by its qualname: the sum over its parameters of the
 * declared width (`width`, the cap where it says nothing) less log2 of the values it accepts (`accepted`), where they
 * are found; never below 0 where the declared width is a number. The cap is the largest declared width of any
 * parameter of the package (`cap`).
 */
export function contracts(
    scopes: readonly { readonly qualname: string; readonly node: Scope }[],
    evaluator: TypeEvaluator,
    inside: (cls: ClassType) => boolean,
): Map<string, Poly> {
    const declared = scopes.map(({ node }) =>
        node.d.params.flatMap((param) => {
            const type = param.d.name && evaluator.getType(param.d.name);
            return type ? [{ name: param.d.name!.d.value, width: width(type, evaluator, inside) }] : [];
        }),
    );
    const largest = cap(declared.flat().map((p) => p.width));
    const found = new Map<string, Poly>();
    scopes.forEach(({ qualname, node }, i) => {
        if (node.nodeType !== ParseNodeType.Function) return;
        let contract = Poly.ZERO;
        for (const param of declared[i]!) {
            const values = accepted(node, param.name, evaluator);
            if (values === ALL) continue;
            const told = param.width ?? largest;
            const hidden = told.minus(Poly.of(Math.log2(Math.max(values.size, 1))));
            contract = contract.plus(hidden.isConstant() ? Poly.of(Math.max(hidden.constant, 0)) : hidden);
        }
        if (contract.compare(Poly.ZERO) !== 'equal')
            found.set(qualname, contract.plus(found.get(qualname) ?? Poly.ZERO));
    });
    return found;
}

/** Every value: what was not found to be fewer. */
const ALL = 'all';

/** Values of a parameter: every one, or those among a finite set of constants, each by the checker's printed type. */
type Values = typeof ALL | ReadonlySet<string>;

const NONE: Values = new Set();

/**
 * The values of the parameter `name` that `fn` accepts, those that reach no `raise` (ACCEPTED_FOUND), as far as it
 * finds them, else `ALL`. The values reaching each statement are narrowed by the tests that lead there of the
 * parameter against constants the checker gives a literal type: `==`, `!=`, `is`, `is not`, `in` and `not in` a
 * display, `not`, `and`, `or`, in an `if` or `assert`, and the value and literal patterns of a `match` on it. A
 * `return`, or the end of the body, accepts the values reaching it; a `raise` rejects them. Any other statement is not
 * entered (a loop, `try`, `with`): it accepts the values reaching it where it holds a `return`, and lets them go on, so
 * a `raise` inside it rejects nothing. A parameter assigned in the body is not followed. A lookup that raises (`HANDLERS[name]`) is no test: the checker types a dict display
 * `dict[str, V]`, not by its keys, so it does not yield them.
 */
function accepted(fn: FunctionNode, name: string, evaluator: TypeEvaluator): Values {
    for (const node of ownNodes(statements(fn.d.suite))) {
        if (node.nodeType === ParseNodeType.Name && node.d.value === name && isTarget(node)) return ALL;
    }
    const constant = (expr: ExpressionNode): string | undefined => {
        const type = evaluator.getType(expr);
        if (!type) return undefined;
        if (isNoneInstance(type)) return 'None';
        return isClassInstance(type) && type.priv.literalValue !== undefined ? evaluator.printType(type) : undefined;
    };
    const constants = (exprs: readonly ExpressionNode[]): ReadonlySet<string> | undefined => {
        const found = exprs.map(constant);
        return found.every((c) => c !== undefined) ? new Set(found) : undefined;
    };
    const isParam = (expr: ExpressionNode) => expr.nodeType === ParseNodeType.Name && expr.d.value === name;

    /** The values of `going` on which `test` holds, and those on which it fails. */
    const test = (expr: ExpressionNode, going: Values): [Values, Values] => {
        if (expr.nodeType === ParseNodeType.UnaryOperation && expr.d.operator === OperatorType.Not) {
            const [holds, fails] = test(expr.d.expr, going);
            return [fails, holds];
        }
        if (expr.nodeType !== ParseNodeType.BinaryOperation) return [going, going];
        const { leftExpr: left, rightExpr: right, operator } = expr.d;
        if (operator === OperatorType.And) {
            const [l, lf] = test(left, going);
            const [both, rf] = test(right, l);
            return [both, join(lf, rf)];
        }
        if (operator === OperatorType.Or) {
            const [l, lf] = test(left, going);
            const [r, neither] = test(right, lf);
            return [join(l, r), neither];
        }
        const other = isParam(left) ? right : isParam(right) ? left : undefined;
        if (!other) return [going, going];
        let set: ReadonlySet<string> | undefined;
        if (EQUAL.has(operator) || UNEQUAL.has(operator)) {
            const c = constant(other);
            set = c === undefined ? undefined : new Set([c]);
        } else if ((operator === OperatorType.In || operator === OperatorType.NotIn) && other === right) {
            const items =
                right.nodeType === ParseNodeType.Tuple
                    ? right.d.items
                    : right.nodeType === ParseNodeType.List || right.nodeType === ParseNodeType.Set
                      ? right.d.items
                      : undefined;
            set = items && constants(items);
        }
        if (!set) return [going, going];
        const [holds, fails] = [meet(going, set), without(going, set)];
        return UNEQUAL.has(operator) || operator === OperatorType.NotIn ? [fails, holds] : [holds, fails];
    };

    /** What a suite does with the values reaching it: those that go on past it, and those it accepts by returning. */
    const suite = (stmts: readonly ParseNode[], going: Values): [Values, Values] => {
        let returned = NONE;
        for (const stmt of stmts) {
            const [on, back] = statement(stmt, going);
            [going, returned] = [on, join(returned, back)];
        }
        return [going, returned];
    };

    const statement = (stmt: ParseNode, going: Values): [Values, Values] => {
        switch (stmt.nodeType) {
            case ParseNodeType.Return:
                return [NONE, going];
            case ParseNodeType.Raise:
                return [NONE, NONE];
            case ParseNodeType.Assert:
                return [test(stmt.d.testExpr, going)[0], NONE];
            case ParseNodeType.If: {
                const [holds, fails] = test(stmt.d.testExpr, going);
                const orElse = stmt.d.elseSuite;
                const otherwise = !orElse ? [] : orElse.nodeType === ParseNodeType.If ? [orElse] : statements(orElse);
                const [a, ra] = suite(statements(stmt.d.ifSuite), holds);
                const [b, rb] = suite(otherwise, fails);
                return [join(a, b), join(ra, rb)];
            }
            case ParseNodeType.Match: {
                let [rest, on, returned] = [going, NONE, NONE];
                for (const c of stmt.d.cases) {
                    const set = isParam(stmt.d.expr) ? patternConstants(c.d.pattern) : undefined;
                    const into = c.d.isIrrefutable ? rest : set ? meet(rest, set) : rest;
                    const [after, back] = suite(statements(c.d.suite), into);
                    [on, returned] = [join(on, after), join(returned, back)];
                    if (!c.d.guardExpr) rest = c.d.isIrrefutable ? NONE : set ? without(rest, set) : rest;
                }
                return [join(on, rest), returned];
            }
            default: {
                const returns = [...ownNodes([stmt])].some((n) => n.nodeType === ParseNodeType.Return);
                return [going, returns ? going : NONE];
            }
        }
    };

    /** The constants a pattern matches, where it matches only constants: a literal, a value, an or of them. */
    const patternConstants = (pattern: PatternAtomNode): ReadonlySet<string> | undefined => {
        switch (pattern.nodeType) {
            case ParseNodeType.PatternLiteral:
            case ParseNodeType.PatternValue:
                return constants([pattern.d.expr]);
            case ParseNodeType.PatternAs: {
                if (pattern.d.target) return undefined;
                const sets = pattern.d.orPatterns.map(patternConstants);
                return sets.every((s) => s) ? new Set(sets.flatMap((s) => [...s!])) : undefined;
            }
            default:
                return undefined;
        }
    };

    const [end, returned] = suite(statements(fn.d.suite), ALL);
    return join(end, returned);
}

const EQUAL: ReadonlySet<OperatorType> = new Set([OperatorType.Equals, OperatorType.Is]);
const UNEQUAL: ReadonlySet<OperatorType> = new Set([OperatorType.NotEquals, OperatorType.IsNot]);

function join(a: Values, b: Values): Values {
    return a === ALL || b === ALL ? ALL : new Set([...a, ...b]);
}

function meet(a: Values, b: ReadonlySet<string>): Values {
    return a === ALL ? b : new Set([...a].filter((v) => b.has(v)));
}

function without(a: Values, b: ReadonlySet<string>): Values {
    return a === ALL ? ALL : new Set([...a].filter((v) => !b.has(v)));
}
