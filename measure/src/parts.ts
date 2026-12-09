/**
 * A package's parts, each a function or method, and the package's definitions each names, as the checker resolves
 * them.
 */

import * as AnalyzerNodeInfo from '#pyright/analyzer/analyzerNodeInfo';
import { type Declaration, DeclarationType } from '#pyright/analyzer/declaration';
import * as ParseTreeUtils from '#pyright/analyzer/parseTreeUtils';
import { ParseTreeWalker } from '#pyright/analyzer/parseTreeWalker';
import type { Symbol } from '#pyright/analyzer/symbol';
import {
    isTupleClass,
    isTupleIndexUnambiguous,
    isUnboundedTupleClass,
    lookUpClassMember,
} from '#pyright/analyzer/typeUtils';
import { type ClassType, isClassInstance, isInstantiableClass, isModule, ModuleType } from '#pyright/analyzer/types';
import {
    type ExpressionNode,
    type FunctionNode,
    type IndexNode,
    type NameNode,
    type ParseNode,
    ParseNodeType,
} from '#pyright/parser/parseNodes';
import { OperatorType } from '#pyright/parser/tokenizerTypes';

import { checkedReach } from './components';
import type { Part } from './part';
import type { CheckedPackage } from './program';

/**
 * The parts of a package, in source order of its modules in order of path: each function, and each method of its
 * classes, nested classes included, wherever a statement holds it, but none inside another function.
 *
 * A part's `names` are where the checker finds the declarations of each name and attribute it mentions: in its
 * decorators, defaults, annotations and body, nested functions and lambdas included. A declaration lands in a
 * definition of the package, else nowhere: a parameter, local, type parameter or nested function is none, nor is a
 * module, nor anything outside the package. An import is followed to what it imports. An attribute is resolved
 * through the type of what holds it, so an attribute a subclass assigns lands in its base class's declaration of it,
 * and a reference with several declarations (on a union, say) names each.
 *
 * A part's `lookups` are what lands outside the package (`builtins.str.strip`, `json.loads`), save in an annotation,
 * whose outside types are for widths to price; and each constant position it reads in a fixed-length tuple.
 *
 * In code the checker judges unreachable, where it gives no declarations, a name is looked up by scope, as the binder
 * sees it, and an attribute only where what holds it is a class or a module by its declarations, never through the
 * type of a value.
 */
export function parts(checked: CheckedPackage): Part[] {
    const modules = new Map(checked.modules.map((m) => [m.uri.key, m.name]));
    const land = lander(checked, modules);
    const declarations = declarer(checked);
    const reach = checkedReach(checked);
    return checked.modules.flatMap((module) =>
        functions(module.tree.d.statements, module.name).map(({ qualname, node }) => {
            const names = new Set<string>();
            const named = new Map<NameNode, Set<string>>();
            const lookups = new Map<ParseNode, Set<string>>();
            const add = <K>(map: Map<K, Set<string>>, key: K, value: string) => {
                const at = map.get(key);
                if (at) at.add(value);
                else map.set(key, new Set([value]));
            };
            for (const name of references(node)) {
                for (const decl of declarations(name)) {
                    const landed = land(decl);
                    if (landed === undefined || landed.qualname === qualname) continue;
                    if (landed.outside) {
                        if (!ParseTreeUtils.isWithinTypeAnnotation(name, /* requireQuotedAnnotation */ false)) {
                            add(lookups, name, landed.qualname);
                        }
                    } else {
                        names.add(landed.qualname);
                        add(named, name, landed.qualname);
                    }
                }
            }
            for (const [index, position] of positions(checked, node)) add(lookups, index, position);
            return { qualname, node, names, references: named, lookups, reach };
        }),
    );
}

/** Each function among `nodes` and what they hold, not looking into a function, with its qualname. */
function functions(
    nodes: readonly (ParseNode | undefined)[],
    prefix: string,
): { qualname: string; node: FunctionNode }[] {
    return nodes.flatMap((node) => {
        if (!node) return [];
        switch (node.nodeType) {
            case ParseNodeType.Function:
                return [{ qualname: `${prefix}.${node.d.name.d.value}`, node }];
            case ParseNodeType.Class:
                return functions(node.d.suite.d.statements, `${prefix}.${node.d.name.d.value}`);
            default:
                return functions(new ParseTreeWalker().visitNode(node), prefix);
        }
    });
}

/** The name nodes under `node` that `ast` shows as a `Name`, or as an `Attribute`'s `attr`: not what a `def`,
 * `class`, parameter, keyword argument, `import`, `global` or capture pattern introduces. */
function references(node: FunctionNode): NameNode[] {
    const found: NameNode[] = [];
    new (class extends ParseTreeWalker {
        override visitName(name: NameNode): boolean {
            if (isReference(name)) found.push(name);
            return true;
        }
    })().walk(node);
    return found;
}

function isReference(name: NameNode): boolean {
    const parent = name.parent;
    switch (parent?.nodeType) {
        case undefined:
            return false;
        case ParseNodeType.Function: // its return annotation is one
        case ParseNodeType.Class:
        case ParseNodeType.Parameter: // its annotation is one
        case ParseNodeType.TypeParameter:
        case ParseNodeType.TypeAlias:
        case ParseNodeType.Argument:
        case ParseNodeType.Except:
        case ParseNodeType.PatternClassArgument:
            return parent.d.name !== name;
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

/** The declarations of a reference: the checker's, or, in code it judges unreachable, by scope. */
function declarer(checked: CheckedPackage) {
    const { evaluator } = checked;
    const nodeInfo = AnalyzerNodeInfo.getInfoReader(checked.program);

    /** The classes and modules `symbol` is by its declarations, or the module it is if an import implies it. */
    const holders = (symbol: Symbol): (ClassType | ModuleType)[] => {
        const implied = symbol.getSynthesizedType()?.type;
        if (implied) return isModule(implied) ? [implied] : [];
        return symbol.getDeclarations().flatMap((decl) => {
            const resolved = evaluator.resolveAliasDeclaration(decl, /* resolveLocalNames */ true, {
                allowExternallyHiddenAccess: true,
            });
            if (resolved?.type !== DeclarationType.Class && resolved?.type !== DeclarationType.Alias) return [];
            const type = evaluator.getInferredTypeOfDeclaration(symbol, decl);
            return type && (isInstantiableClass(type) || isModule(type)) ? [type] : [];
        });
    };

    /** The symbols `expr` may be, without types: a name's by scope, an attribute's of what holds it. */
    const symbols = (expr: ExpressionNode): Symbol[] => {
        switch (expr.nodeType) {
            case ParseNodeType.Name: {
                const found = evaluator.lookUpSymbolRecursive(expr, expr.d.value, /* honorCodeFlow */ true);
                return found ? [found.symbol] : [];
            }
            case ParseNodeType.MemberAccess:
                return symbols(expr.d.leftExpr)
                    .flatMap(holders)
                    .flatMap((holder) => {
                        const name = expr.d.member.d.value;
                        const member = isModule(holder)
                            ? ModuleType.getField(holder, name)
                            : lookUpClassMember(holder, name)?.symbol;
                        return member ? [member] : [];
                    });
            default:
                return [];
        }
    };

    return (name: NameNode): readonly Declaration[] => {
        if (!AnalyzerNodeInfo.isCodeUnreachable(name, nodeInfo)) {
            return evaluator.getDeclInfoForNameNode(name)?.decls ?? [];
        }
        const parent = name.parent;
        if (parent?.nodeType === ParseNodeType.MemberAccess && parent.d.member === name) {
            return symbols(parent).flatMap((symbol) => symbol.getDeclarations());
        }
        return evaluator.getDeclInfoForNameNode(name, /* skipUnreachableCode */ false)?.decls ?? [];
    };
}

/** Where a declaration lands: the qualname of a definition of the package (a module's by `modules`, uri key to
 * dotted name), or of a member outside it (its module by the checker's name for it), `outside`; or undefined, for a
 * module, a parameter, a local, a type parameter. */
function lander(checked: CheckedPackage, modules: ReadonlyMap<string, string>) {
    const nodeInfo = AnalyzerNodeInfo.getInfoReader(checked.program);
    return (decl: Declaration): { qualname: string; outside: boolean } | undefined => {
        const resolved = checked.evaluator.resolveAliasDeclaration(decl, /* resolveLocalNames */ true, {
            allowExternallyHiddenAccess: true,
        });
        if (!resolved) return undefined;
        const inside = modules.get(resolved.uri.key);
        const module = inside ?? resolved.moduleName;
        /** `name` qualified by the module and the classes that hold `node`; undefined inside a function. */
        const qualify = (node: ParseNode, name: string) => {
            const classes = enclosingClasses(node);
            return classes && [module, ...classes, name].join('.');
        };
        const qualname = ((): string | undefined => {
            switch (resolved.type) {
                case DeclarationType.Function:
                case DeclarationType.Class:
                case DeclarationType.TypeAlias:
                    return qualify(resolved.node.parent!, resolved.node.d.name.d.value);
                case DeclarationType.SpecialBuiltInClass: {
                    const name = resolved.node.d.valueExpr;
                    return name.nodeType === ParseNodeType.Name ? qualify(resolved.node, name.d.value) : undefined;
                }
                case DeclarationType.Variable: {
                    if (resolved.node.nodeType !== ParseNodeType.Name) return undefined;
                    const name = resolved.node.d.value;
                    if (resolved.isDefinedByMemberAccess) {
                        const method = ParseTreeUtils.getEnclosingFunction(resolved.node);
                        const cls = method && ParseTreeUtils.getEnclosingClass(method, /* stopAtFunction */ true);
                        return cls && qualify(cls.parent!, `${cls.d.name.d.value}.${name}`);
                    }
                    const scope = ParseTreeUtils.getEvaluationScopeNode(resolved.node, nodeInfo).node;
                    switch (scope.nodeType) {
                        case ParseNodeType.Module:
                            return `${module}.${name}`;
                        case ParseNodeType.Class:
                            return qualify(scope, name);
                        default:
                            return undefined;
                    }
                }
                default: // a module (Alias), Param, TypeParam, Intrinsic
                    return undefined;
            }
        })();
        return qualname === undefined ? undefined : { qualname, outside: inside === undefined };
    };
}

/** The positions `function` reads by a constant index in a value of a fixed-length tuple type, by its `Index` node:
 * the type as the checker prints it, and the position, from 0. */
function positions(checked: CheckedPackage, function_: FunctionNode): [IndexNode, string][] {
    const found: [IndexNode, string][] = [];
    new (class extends ParseTreeWalker {
        override visitIndex(index: IndexNode): boolean {
            const type = checked.evaluator.getType(index.d.leftExpr);
            const at =
                index.d.items.length === 1 && !index.d.trailingComma
                    ? constant(index.d.items[0]!.d.valueExpr)
                    : undefined;
            if (
                at !== undefined &&
                type &&
                isClassInstance(type) &&
                isTupleClass(type) &&
                type.priv.tupleTypeArgs &&
                !isUnboundedTupleClass(type) &&
                isTupleIndexUnambiguous(type, at)
            ) {
                const length = type.priv.tupleTypeArgs.length;
                found.push([index, `${checked.evaluator.printType(type)}[${(at + length) % length}]`]);
            }
            return true;
        }
    })().walk(function_);
    return found;
}

/** An integer literal's value, negated or not; else undefined. */
function constant(expr: ExpressionNode): number | undefined {
    if (expr.nodeType === ParseNodeType.Number && expr.d.isInteger && typeof expr.d.value === 'number')
        return expr.d.value;
    if (expr.nodeType === ParseNodeType.UnaryOperation && expr.d.operator === OperatorType.Subtract) {
        const value = constant(expr.d.expr);
        return value === undefined ? undefined : -value;
    }
    return undefined;
}

/** The names of the classes that hold `node`, outermost first, up to its module; undefined if a function, lambda or
 * comprehension holds it. */
function enclosingClasses(node: ParseNode): string[] | undefined {
    const names: string[] = [];
    for (let n: ParseNode | undefined = node; n; n = n.parent) {
        switch (n.nodeType) {
            case ParseNodeType.Class:
                names.unshift(n.d.name.d.value);
                break;
            case ParseNodeType.Function:
            case ParseNodeType.Lambda:
            case ParseNodeType.Comprehension:
                return undefined;
        }
    }
    return names;
}
