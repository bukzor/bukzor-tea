/**
 * The facts a part leaves its reader to find elsewhere (UNTOLD in `../claims.md`), each place one, by the written rule
 * `../formalization.certification.d/untold.rule.md` read through TRACING_COSTS (`../simpler.md`): an untold fact is an
 * edge the code hides from its reader. What the checker or the code in place tells is no such fact.
 */

import * as AnalyzerNodeInfo from '#pyright/analyzer/analyzerNodeInfo';
import { DeclarationType } from '#pyright/analyzer/declaration';
import * as ParseTreeUtils from '#pyright/analyzer/parseTreeUtils';
import { ParseTreeWalker } from '#pyright/analyzer/parseTreeWalker';
import { isNoneInstance, isPartlyUnknown } from '#pyright/analyzer/typeUtils';
import { ClassType, type Type, isClassInstance, isUnion } from '#pyright/analyzer/types';
import {
    type ExpressionNode,
    type IndexNode,
    type NameNode,
    type ParseNode,
    ParseNodeType,
} from '#pyright/parser/parseNodes';
import { OperatorType } from '#pyright/parser/tokenizerTypes';

import { type Reach, type Scope, children, components, ownNodes, roots, scopeNodes } from './components';
import type { CheckedPackage } from './program';

/** One place that leaves a fact untold, and what kind: `type NAME`, `return`, `literal VALUE`, `index`, `unpack`,
 * `arith` or `choice`. */
export interface Untold {
    readonly node: ParseNode;
    readonly what: string;
}

/**
 * For each part of the package, given the constant positions it reads in fixed-length tuples (as `Part.lookups` has
 * them), the places of its own code that leave a fact untold:
 *
 * - a type: a parameter the checker knows no whole type for (no annotation, default or context gives one), and, of a
 *   function with no return annotation, each component that returns or yields a value, since each output's type is
 *   untold, as SIGNATURE_BY_USE charges a return annotation per component
 * - a meaning: a constant (a number, or a string not a docstring nor in an annotation) that its type does not tell,
 *   where it is tested (an operand of `==`, `!=`, `is`, an element of what `in` searches, a `match` pattern), the
 *   value it stands for written elsewhere, or where its value stands bare at another place of the package too, the
 *   copies agreeing by no statement. A type tells a constant where the checker expects it of a type of finitely many
 *   values (a `Literal`, an enum, `bool`), or tests it against a value of one. `0`, `1` and `""` are plainly themselves
 *   (the rule's), a constant bound whole to a name (an assignment, a default) is the name's definition, and a number
 *   indexing or slicing is a position, counted only below
 * - a field by position: a constant position read in a fixed-length tuple, and a tuple unpacked from a value not
 *   written in place, once a site
 * - a choice: a product with a truth value (a case chosen by arithmetic)
 * - a destination: a call of what a lookup found, and a lookup by a computed key in a table at a module's level
 */
export function untold(
    checked: CheckedPackage,
    reach: Reach,
): (scope: Scope, positions: readonly ParseNode[]) => Untold[] {
    const { evaluator } = checked;
    const nodeInfo = AnalyzerNodeInfo.getInfoReader(checked.program);
    const modules = new Set(checked.modules.map((m) => m.uri.key));

    /** Whether a type has finitely many values, each told by the type. */
    const finite = (type: Type | undefined): boolean =>
        !!type &&
        (isUnion(type) ? type.priv.subtypes : [type]).every(
            (t) =>
                isClassInstance(t) &&
                (t.priv.literalValue !== undefined ||
                    isNoneInstance(t) ||
                    ClassType.isEnumClass(t) ||
                    ClassType.isBuiltIn(t, 'bool')),
        );

    /** Whether the checker tells what a constant means: by the type it expects of it, or of what it is tested against. */
    const told = (expr: ExpressionNode): boolean => {
        const expected = evaluator.getExpectedType(expr);
        if (expected?.node === expr && finite(expected.type)) return true;
        const against = tested(expr);
        return !!against && finite(evaluator.getType(against));
    };

    /** The places of every constant of the package that stands bare, by its value. */
    const bare = new Map<string, number>();
    const literals = new Map<ParseNode, { key: string; expr: ExpressionNode }>();
    new (class extends ParseTreeWalker {
        override visitNode(node: ParseNode) {
            const literal = literalOf(node);
            if (literal && !exempt(literal.expr) && !told(literal.expr)) {
                literals.set(node, literal);
                bare.set(literal.key, (bare.get(literal.key) ?? 0) + 1);
            }
            return super.visitNode(node);
        }
    })().walkMultiple(checked.modules.map((m) => m.tree));

    /** Whether a name is a variable at a module's level of the package. */
    const isTable = (name: NameNode): boolean =>
        (evaluator.getDeclInfoForNameNode(name)?.decls ?? []).some((decl) => {
            const resolved = evaluator.resolveAliasDeclaration(decl, /* resolveLocalNames */ true);
            return (
                resolved?.type === DeclarationType.Variable &&
                modules.has(resolved.uri.key) &&
                ParseTreeUtils.getEvaluationScopeNode(resolved.node, nodeInfo).node.nodeType === ParseNodeType.Module
            );
        });

    const isBool = (expr: ExpressionNode): boolean => {
        const type = evaluator.getType(expr);
        return !!type && isClassInstance(type) && ClassType.isBuiltIn(type, 'bool');
    };

    return (scope, positions) => {
        const found: Untold[] = [];
        const at = (node: ParseNode, what: string) => found.push({ node, what });
        for (const param of scope.d.params) {
            const name = param.d.name;
            if (!name || param.d.annotation || param.d.annotationComment) continue;
            const type = evaluator.getType(name);
            if (!type || isPartlyUnknown(type)) at(param, `type ${name.d.value}`);
        }
        if (scope.nodeType === ParseNodeType.Function && !scope.d.returnAnnotation && !scope.d.funcAnnotationComment) {
            for (const component of components(scope, reach)) {
                const giving = component.find((unit) => unit.element || [...scopeNodes(roots(unit))].some(givesValue));
                if (giving) at(giving.node, 'return');
            }
        }
        const read = new Set(positions);
        for (const node of ownNodes(children(scope))) {
            const literal = literals.get(node);
            if (literal) {
                const plain = PLAIN.has(literal.key);
                if (!plain && (tested(literal.expr) || bare.get(literal.key)! > 1)) at(node, `literal ${literal.key}`);
                continue;
            }
            switch (node.nodeType) {
                case ParseNodeType.Index:
                    if (read.has(node)) at(node, 'index');
                    else if (chosen(node, isTable)) at(node, 'choice');
                    break;
                case ParseNodeType.BinaryOperation:
                    if (
                        node.d.operator === OperatorType.Multiply &&
                        (isBool(node.d.leftExpr) || isBool(node.d.rightExpr))
                    )
                        at(node, 'arith');
                    break;
                case ParseNodeType.Assignment:
                    if (isUnpacking(node.d.leftExpr) && !isDisplay(node.d.rightExpr)) at(node, 'unpack');
                    break;
                case ParseNodeType.For:
                case ParseNodeType.ComprehensionFor:
                    if (isUnpacking(node.d.targetExpr)) at(node, 'unpack');
                    break;
            }
        }
        return found;
    };
}

/** Constants plainly themselves. */
const PLAIN: ReadonlySet<string> = new Set(['0', '-0', '1', '-1', '""']);

/** A constant at `node`: the expression it stands as (a number with its sign), and its value as written in Python. */
function literalOf(node: ParseNode): { key: string; expr: ExpressionNode } | undefined {
    if (node.nodeType === ParseNodeType.Number) {
        const parent = node.parent;
        const signed =
            parent?.nodeType === ParseNodeType.UnaryOperation &&
            (parent.d.operator === OperatorType.Subtract || parent.d.operator === OperatorType.Add);
        const sign = signed && parent.d.operator === OperatorType.Subtract ? '-' : '';
        const value = typeof node.d.value === 'number' && !node.d.isInteger && Number.isInteger(node.d.value);
        const text = `${sign}${String(node.d.value)}${value ? '.0' : ''}${node.d.isImaginary ? 'j' : ''}`;
        return { key: text, expr: signed ? parent : node };
    }
    if (
        node.nodeType === ParseNodeType.StringList &&
        node.d.strings.every((s) => s.nodeType === ParseNodeType.String)
    ) {
        return { key: JSON.stringify(node.d.strings.map((s) => s.d.value).join('')), expr: node };
    }
    return undefined;
}

/** Whether a constant is no meaning to find: a docstring, in an annotation, bound whole to a name, or a number
 * indexing or slicing. */
function exempt(expr: ExpressionNode): boolean {
    const parent = expr.parent;
    if (parent?.nodeType === ParseNodeType.StatementList) return true;
    if (parent?.nodeType === ParseNodeType.Parameter && parent.d.defaultValue === expr) return true;
    if (parent?.nodeType === ParseNodeType.Assignment && parent.d.rightExpr === expr) {
        const target =
            parent.d.leftExpr.nodeType === ParseNodeType.TypeAnnotation
                ? parent.d.leftExpr.d.valueExpr
                : parent.d.leftExpr;
        if (target.nodeType === ParseNodeType.Name || target.nodeType === ParseNodeType.MemberAccess) return true;
    }
    const number = expr.nodeType !== ParseNodeType.StringList;
    for (let child: ParseNode = expr, node: ParseNode | undefined = parent; node; child = node, node = node.parent) {
        switch (node.nodeType) {
            case ParseNodeType.Parameter:
                if (child === node.d.annotation || child === node.d.annotationComment) return true;
                break;
            case ParseNodeType.Function:
                if (child === node.d.returnAnnotation || child === node.d.funcAnnotationComment) return true;
                return false;
            case ParseNodeType.TypeAnnotation:
                if (child === node.d.annotation) return true;
                break;
            case ParseNodeType.TypeAlias:
                return true;
            case ParseNodeType.Index:
                if (number && child !== node.d.leftExpr) return true;
                if (isName(node.d.leftExpr, 'Literal')) return true;
                break;
            case ParseNodeType.Lambda:
            case ParseNodeType.Class:
            case ParseNodeType.Suite:
            case ParseNodeType.Module:
                return false;
        }
    }
    return false;
}

/** What a constant is tested against, where it is: the other operand of `==`, `!=`, `is` or `is not`, what searches a
 * display of it by `in` or `not in`, or the subject of a `match` it is a pattern of. */
function tested(expr: ExpressionNode): ExpressionNode | undefined {
    const parent = expr.parent;
    if (parent?.nodeType === ParseNodeType.BinaryOperation && TESTS.has(parent.d.operator)) {
        return parent.d.leftExpr === expr ? parent.d.rightExpr : parent.d.leftExpr;
    }
    if (
        (parent?.nodeType === ParseNodeType.Tuple ||
            parent?.nodeType === ParseNodeType.List ||
            parent?.nodeType === ParseNodeType.Set) &&
        parent.parent?.nodeType === ParseNodeType.BinaryOperation &&
        (parent.parent.d.operator === OperatorType.In || parent.parent.d.operator === OperatorType.NotIn) &&
        parent.parent.d.rightExpr === parent
    ) {
        return parent.parent.d.leftExpr;
    }
    if (parent?.nodeType === ParseNodeType.PatternLiteral) {
        for (let node: ParseNode | undefined = parent; node; node = node.parent) {
            if (node.nodeType === ParseNodeType.Match) return node.d.expr;
        }
    }
    return undefined;
}

const TESTS: ReadonlySet<OperatorType> = new Set([
    OperatorType.Equals,
    OperatorType.NotEquals,
    OperatorType.Is,
    OperatorType.IsNot,
]);

/** Whether a lookup chooses where to go at run time: it is called, or it reads a module's table by a key not
 * constant. A lookup assigned or deleted chooses nothing a reader follows. */
function chosen(index: IndexNode, isTable: (name: NameNode) => boolean): boolean {
    const parent = index.parent;
    if (parent?.nodeType === ParseNodeType.Call && parent.d.leftExpr === index) return true;
    if (parent?.nodeType === ParseNodeType.Assignment && parent.d.leftExpr === index) return false;
    if (parent?.nodeType === ParseNodeType.AugmentedAssignment && parent.d.leftExpr === index) return false;
    if (parent?.nodeType === ParseNodeType.Del) return false;
    const [item, ...more] = index.d.items;
    if (!item || more.length || index.d.trailingComma) return false;
    const key = item.d.valueExpr;
    if (key.nodeType === ParseNodeType.Slice || literalOf(key) || literalOf(childOf(key))) return false;
    return index.d.leftExpr.nodeType === ParseNodeType.Name && isTable(index.d.leftExpr);
}

/** A signed number's number; else the expression itself. */
function childOf(expr: ExpressionNode): ParseNode {
    return expr.nodeType === ParseNodeType.UnaryOperation ? expr.d.expr : expr;
}

/** Whether a target unpacks two or more positions. */
function isUnpacking(target: ExpressionNode): boolean {
    return (
        (target.nodeType === ParseNodeType.Tuple || target.nodeType === ParseNodeType.List) && target.d.items.length > 1
    );
}

/** Whether an expression writes its positions in place: a tuple or list display, not a comprehension. */
function isDisplay(expr: ExpressionNode): boolean {
    return (
        (expr.nodeType === ParseNodeType.Tuple || expr.nodeType === ParseNodeType.List) &&
        !expr.d.items.some((item) => item.nodeType === ParseNodeType.Comprehension)
    );
}

/** Whether a node gives its part's caller a value: a `return` of one, a `yield`. */
function givesValue(node: ParseNode): boolean {
    return (
        (node.nodeType === ParseNodeType.Return && !!node.d.expr) ||
        node.nodeType === ParseNodeType.Yield ||
        node.nodeType === ParseNodeType.YieldFrom
    );
}

function isName(expr: ExpressionNode, name: string): boolean {
    return (
        (expr.nodeType === ParseNodeType.Name && expr.d.value === name) ||
        (expr.nodeType === ParseNodeType.MemberAccess && expr.d.member.d.value === name)
    );
}
