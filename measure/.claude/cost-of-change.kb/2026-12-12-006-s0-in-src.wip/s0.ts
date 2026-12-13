/**
 * s₀, the clean room's baseline measure (`../clean-room/procedure.md`, item 10), as
 * `../formalization.certification.d/s0.spec.md` specifies it:
 *
 *     s₀ = Σ over the package's decision sites d of |edit(d)| + |read(d)|
 *
 * counted in tokens, pyright's less comments, newlines, indents and dedents, each once per site however many reasons
 * put it in a set. A site is named, a definition at module or class level, or unnamed: equal literals, a string key,
 * a parallel case analysis. The package's tests, where it has them, cap the search an unnamed site costs.
 */

import * as fs from 'node:fs';
import * as path from 'node:path';

import * as AnalyzerNodeInfo from '#pyright/analyzer/analyzerNodeInfo';
import * as ParseTreeUtils from '#pyright/analyzer/parseTreeUtils';
import { ParseTreeWalker } from '#pyright/analyzer/parseTreeWalker';
import { EnumLiteral, isClassInstance } from '#pyright/analyzer/types';
import { convertOffsetToPosition } from '#pyright/common/positionUtils';
import {
    type AssignmentNode,
    type AugmentedAssignmentNode,
    type BinaryOperationNode,
    type ClassNode,
    type ExpressionNode,
    type FunctionNode,
    type IfNode,
    type LambdaNode,
    type MatchNode,
    type ModuleNode,
    type NameNode,
    type ParseNode,
    ParseNodeType,
    type PatternLiteralNode,
    type PatternValueNode,
    type TypeAliasNode,
    type TypeAnnotationNode,
} from '#pyright/parser/parseNodes';
import { OperatorType, StringTokenFlags, TokenType } from '#pyright/parser/tokenizerTypes';

import { declarer, isReference, lander, path as within } from './parts';
import { type CheckedPackage, type Module, type Sources, checkPackage } from './program';
import { refuseSyntaxErrors } from './score';

/** One token of a set: its module's path, as in `Sources`, its line from 1, and its text. */
export interface Token {
    readonly path: string;
    readonly line: number;
    readonly text: string;
}

/**
 * One decision site and its sets, each in source order. `name` is a named site's qualname (`Module.name` then
 * Python's `__qualname__`); for an unnamed one, its kind and what it varies: `literal 1.2`, `key "total"`,
 * `cases "a", "b"`, `cases Color`.
 */
export interface Site {
    readonly kind: 'named' | 'literal' | 'key' | 'cases';
    readonly name: string;
    readonly edit: readonly Token[];
    readonly read: readonly Token[];
}

/** A package's sites, the named in source order and then the unnamed by their first site, and s₀, their sum. */
export interface S0 {
    readonly sites: readonly Site[];
    readonly total: number;
}

/** Where the package's tests are put among its modules, to be checked with it and told apart from it. */
const TESTS = '__s0_tests__/';

/**
 * s₀ of a package, with its tests (each test module's source by its file name), under the configuration `config`
 * as `checkPackage` takes it. A test is a function whose name starts `test`; a site is under test where one
 * references the definition holding it. Throws a `SyntaxError` as `score` does.
 */
export async function s0(sources: Sources, tests: Readonly<Record<string, string>>, config?: string): Promise<S0> {
    const modules: Record<string, string> = { ...sources.modules };
    for (const [file, text] of Object.entries(tests)) modules[TESTS + file] = text;
    const checked = await checkPackage({ package: sources.package, modules }, config);
    try {
        refuseSyntaxErrors(checked);
        return measure(checked);
    } finally {
        checked.dispose();
    }
}

/**
 * A case's tests, for `s0`: each module of `<pair>/tests/<side>/` named as a test (`test_*.py`, `*_test.py`), where
 * the case is `<pair>/<side>/` (`../test/examples/README.md`, "Tests and specs beside a pair"); none where there is
 * no such directory.
 */
export function testsOf(dir: string): Record<string, string> {
    const tests = path.join(path.dirname(dir), 'tests', path.basename(dir));
    if (!fs.statSync(tests, { throwIfNoEntry: false })?.isDirectory()) return {};
    const files = (fs.readdirSync(tests, { recursive: true, encoding: 'utf8' }) as string[])
        .map((file) => file.split(path.sep).join('/'))
        .filter((file) => /(^|\/)(test_[^/]*|[^/]*_test)\.py$/.test(file))
        .sort();
    return Object.fromEntries(files.map((file) => [file, fs.readFileSync(path.join(tests, file), 'utf8')]));
}

/** s₀ as `s0.json` records it: the total, then each site with its sets' sizes and the lines that hold them. */
export function recorded(result: S0): unknown[] {
    return [
        { s0: result.total },
        ...result.sites.map((s) => ({
            kind: s.kind,
            name: s.name,
            edit: s.edit.length,
            read: s.read.length,
            edits: lines(s.edit),
            reads: lines(s.read),
        })),
    ];
}

/** A set's tokens a line each, as `path:line: token token ...`. */
export function spelled(tokens: readonly Token[]): string[] {
    const lines: string[] = [];
    let last: Token | undefined;
    for (const t of tokens) {
        if (last && last.path === t.path && last.line === t.line) lines[lines.length - 1] += ` ${t.text}`;
        else lines.push(`${t.path}:${t.line}: ${t.text}`);
        last = t;
    }
    return lines;
}

/** The lines holding a set's tokens, a module each, as `path:1-3,7`. */
export function lines(tokens: readonly Token[]): string[] {
    const byPath = new Map<string, number[]>();
    for (const t of tokens) {
        const seen = byPath.get(t.path) ?? [];
        if (seen.at(-1) !== t.line) seen.push(t.line);
        byPath.set(t.path, seen);
    }
    return [...byPath].map(([file, numbers]) => {
        const runs: string[] = [];
        for (let i = 0; i < numbers.length; ) {
            let j = i;
            while (j + 1 < numbers.length && numbers[j + 1] === numbers[j]! + 1) j++;
            runs.push(i === j ? `${numbers[i]}` : `${numbers[i]}-${numbers[j]}`);
            i = j + 1;
        }
        return `${file}:${runs.join(',')}`;
    });
}

/** Token types that are layout, not source. */
const LAYOUT: ReadonlySet<TokenType> = new Set([
    TokenType.NewLine,
    TokenType.Indent,
    TokenType.Dedent,
    TokenType.EndOfStream,
]);

/** A module's counted tokens: their starts, in order, and their ids, from `base`. */
interface Counted {
    readonly module: Module;
    readonly base: number;
    readonly starts: readonly number[];
}

/** A definition at module or class level: its statements, a function's or class's node or an assignment's. */
interface Definition {
    readonly qualname: string;
    readonly nodes: ParseNode[];
}

type Ids = Set<number>;

function measure(checked: CheckedPackage): S0 {
    const { evaluator, program } = checked;
    const nodeInfo = AnalyzerNodeInfo.getInfoReader(program);

    const tokens: Token[] = [];
    const counted = new Map<ModuleNode, Counted>();
    for (const module of checked.modules) {
        const parsed = program.getParseResults(module.uri)!;
        const { tokens: all, lines: rows } = parsed.tokenizerOutput;
        const starts: number[] = [];
        const base = tokens.length;
        for (let i = 0; i < all.count; i++) {
            const t = all.getItemAt(i);
            if (LAYOUT.has(t.type)) continue;
            starts.push(t.start);
            const line = convertOffsetToPosition(t.start, rows).line + 1;
            tokens.push({ path: module.path, line, text: parsed.text.slice(t.start, t.start + t.length) });
        }
        counted.set(module.tree, { module, base, starts });
    }
    const isTest = (module: Module) => module.path.startsWith(TESTS);
    const own = checked.modules.filter((m) => !isTest(m));

    const countedOf = (node: ParseNode): Counted => {
        let root = node;
        while (root.parent) root = root.parent;
        return counted.get(root as ModuleNode)!;
    };
    /** The first of `starts` at or after `offset`. */
    const firstAt = (starts: readonly number[], offset: number): number => {
        let [lo, hi] = [0, starts.length];
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (starts[mid]! < offset) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    };
    /** The ids of the tokens starting in [start, end) of `node`'s module. */
    const span = (node: ParseNode, start: number, end: number): Ids => {
        const { base, starts } = countedOf(node);
        const ids: Ids = new Set();
        for (let i = firstAt(starts, start); i < starts.length && starts[i]! < end; i++) ids.add(base + i);
        return ids;
    };
    const whole = (node: ParseNode): Ids => span(node, node.start, node.start + node.length);
    const statement = (node: ParseNode): Ids => {
        const s = statementOf(node);
        return span(node, s.start, s.end);
    };
    const idOf = (name: NameNode): number => {
        const { base, starts } = countedOf(name);
        return base + firstAt(starts, name.start);
    };

    // Named sites.
    const definitions = new Map<string, Definition>();
    const definedAt = new Map<ParseNode, string>();
    const targets = new Set<NameNode>();
    for (const module of own) {
        const define = (qualname: string, node: ParseNode) => {
            const d = definitions.get(qualname) ?? { qualname, nodes: [] };
            if (!d.nodes.includes(node)) d.nodes.push(node);
            definitions.set(qualname, d);
            definedAt.set(node, qualname);
        };
        const qualify = (node: ParseNode, ...name: string[]) => [module.name, ...within(node), ...name].join('.');
        const bind = (target: ExpressionNode, stmt: ParseNode) => {
            switch (target.nodeType) {
                case ParseNodeType.Name:
                    targets.add(target);
                    define(qualify(stmt, target.d.value), stmt);
                    break;
                case ParseNodeType.TypeAnnotation:
                    bind(target.d.valueExpr, stmt);
                    break;
                case ParseNodeType.Tuple:
                case ParseNodeType.List:
                    for (const item of target.d.items) bind(item, stmt);
                    break;
                case ParseNodeType.Unpack:
                    bind(target.d.expr, stmt);
                    break;
            }
        };
        /** The statement an assignment is, the first of a chain. */
        const outermost = (node: AssignmentNode): ParseNode => {
            let n: ParseNode = node;
            while (n.parent?.nodeType === ParseNodeType.Assignment) n = n.parent;
            return n;
        };
        const atStatement = (node: ParseNode) => node.parent?.nodeType === ParseNodeType.StatementList;
        new (class extends ParseTreeWalker {
            override visitFunction(node: FunctionNode): boolean {
                define(qualify(node), node);
                return false;
            }
            override visitLambda(_: LambdaNode): boolean {
                return false;
            }
            override visitClass(node: ClassNode): boolean {
                define(qualify(node), node);
                return true;
            }
            override visitAssignment(node: AssignmentNode): boolean {
                const stmt = outermost(node);
                if (atStatement(stmt)) bind(node.d.leftExpr, stmt);
                return true;
            }
            override visitTypeAnnotation(node: TypeAnnotationNode): boolean {
                if (atStatement(node)) bind(node.d.valueExpr, node);
                return true;
            }
            override visitAugmentedAssignment(node: AugmentedAssignmentNode): boolean {
                if (atStatement(node)) bind(node.d.leftExpr, node);
                return true;
            }
            override visitTypeAlias(node: TypeAliasNode): boolean {
                targets.add(node.d.name);
                define(qualify(node, node.d.name.d.value), node);
                return false;
            }
        })().walk(module.tree);
    }

    const isCode = (node: ParseNode) => node.nodeType === ParseNodeType.Function || node.nodeType === ParseNodeType.Class;
    /** Every statement a definition's change rewrites: a function's or class's header, an assignment whole. */
    const header = (d: Definition): Ids =>
        union(d.nodes.map((n) => (isCode(n) ? span(n, n.start, headerEnd(n)!) : whole(n))));
    /** A definition whole: a function or class with its body. */
    const body = (d: Definition): Ids => union(d.nodes.map(whole));
    /** A function or method whose every parameter and return is annotated: the checker reports a caller it breaks. */
    const hides = (d: Definition): boolean =>
        d.nodes.every((n) => n.nodeType === ParseNodeType.Function && annotated(n));

    // References, by the checker, from the package and from its tests.
    const modules = new Map(checked.modules.map((m) => [m.uri.key, m.name]));
    const land = lander(checked, modules);
    const declarations = declarer(checked);
    const refersTo = new Map<NameNode, Set<string>>();
    const references = new Map<string, NameNode[]>();
    const tested = new Set<string>();
    for (const module of checked.modules) {
        const test = isTest(module);
        new (class extends ParseTreeWalker {
            override visitName(name: NameNode): boolean {
                if (!isReference(name) || targets.has(name)) return true;
                if (test && !inTest(name)) return true;
                for (const decl of declarations(name)) {
                    const landed = land(decl);
                    if (!landed || landed.outside || !definitions.has(landed.qualname)) continue;
                    if (test) {
                        tested.add(landed.qualname);
                        continue;
                    }
                    const at = refersTo.get(name) ?? new Set();
                    if (at.has(landed.qualname)) continue;
                    at.add(landed.qualname);
                    refersTo.set(name, at);
                    references.set(landed.qualname, [...(references.get(landed.qualname) ?? []), name]);
                }
                return true;
            }
        })().walk(module.tree);
    }
    const namesIn = (read: Ids): Ids => {
        const ids: Ids = new Set();
        for (const [name, qualnames] of refersTo) {
            if (!read.has(idOf(name))) continue;
            for (const q of qualnames) {
                const d = definitions.get(q)!;
                for (const id of hides(d) ? header(d) : body(d)) ids.add(id);
            }
        }
        return ids;
    };
    /** A statement with the whole function or method that holds it, if one does. */
    const scope = (node: ParseNode): Ids => {
        const stmt = statementOf(node).node;
        const holder = stmt.nodeType === ParseNodeType.Function ? stmt : ParseTreeUtils.getEnclosingFunction(stmt);
        return union([statement(node), holder ? whole(holder) : new Set()]);
    };

    const named: Site[] = [...definitions.values()].map((d) => {
        const edit = header(d);
        // The body is read, not written: a class's as a function's.
        const read = union([edit, body(d), ...(hides(d) ? [] : (references.get(d.qualname) ?? []).map(scope))]);
        return site('named', d.qualname, edit, union([read, namesIn(read)]));
    });

    // Unnamed sites.
    const everyBody: Ids = new Set();
    for (const module of own) {
        new (class extends ParseTreeWalker {
            override visitFunction(node: FunctionNode): boolean {
                for (const id of whole(node)) everyBody.add(id);
                return false;
            }
        })().walk(module.tree);
    }
    /** The definition at module or class level holding a node, by its qualname. */
    const holderOf = (node: ParseNode): string | undefined => {
        for (let n: ParseNode | undefined = node; n; n = n.parent) {
            const q = definedAt.get(n);
            if (q) return q;
        }
        return undefined;
    };
    const unnamed = (kind: Site['kind'], name: string, sites: readonly ParseNode[]): [number, Site] => {
        const edit = union(sites.map(statement));
        const searched = !sites.some((s) => tested.has(holderOf(s) ?? ''));
        const read = union([...sites.map(scope), searched ? everyBody : new Set()]);
        return [Math.min(...edit), site(kind, name, edit, union([read, namesIn(read)]))];
    };

    const found: [number, Site][] = [];
    const occurrences = new Map<string, { display: string; nodes: ExpressionNode[] }>();
    for (const module of own) {
        new (class extends ParseTreeWalker {
            override visitNode(node: ParseNode) {
                const literal = literalOf(node);
                if (literal && !PLAIN.has(literal.key) && !inType(literal.expr, nodeInfo)) {
                    const at = occurrences.get(literal.key) ?? { display: literal.display, nodes: [] };
                    at.nodes.push(literal.expr);
                    occurrences.set(literal.key, at);
                }
                return super.visitNode(node);
            }
        })().walk(module.tree);
    }
    for (const { display, nodes } of occurrences.values()) {
        if (nodes.length < 2) continue;
        const keyed = nodes.filter(isKey).length >= 2;
        found.push(unnamed(keyed ? 'key' : 'literal', `${keyed ? 'key' : 'literal'} ${display}`, nodes));
    }

    const analyses = own.flatMap((m) => caseAnalyses(m.tree, (expr) => valueOf(expr, evaluator)));
    for (const group of parallel(analyses)) {
        const count = new Map<string, number>();
        for (const a of group) for (const key of new Set([...a.values.keys(), ...a.enums.keys()])) count.set(key, (count.get(key) ?? 0) + 1);
        const shared = (key: string) => count.get(key)! >= 2;
        const sites = group.flatMap((a) => [
            ...[...a.values].filter(([key]) => shared(key)).flatMap(([, v]) => v.nodes),
            ...[...a.enums].filter(([key]) => shared(key)).flatMap(([, nodes]) => nodes),
        ]);
        const names = new Set<string>();
        for (const a of group) {
            for (const [key, v] of a.values) if (shared(key) && !v.member) names.add(v.display);
            for (const key of a.enums.keys()) if (shared(key)) names.add(key.slice(key.lastIndexOf('.') + 1));
        }
        found.push(unnamed('cases', `cases ${[...names].sort().join(', ')}`, sites));
    }

    const sites = [...named, ...found.sort(([a], [b]) => a - b).map(([, s]) => s)];
    return { sites, total: sites.reduce((sum, s) => sum + s.edit.length + s.read.length, 0) };

    function site(kind: Site['kind'], name: string, edit: Ids, read: Ids): Site {
        const ordered = (ids: Ids) => [...ids].sort((a, b) => a - b).map((id) => tokens[id]!);
        return { kind, name, edit: ordered(edit), read: ordered(read) };
    }
}

function union(sets: readonly Iterable<number>[]): Set<number> {
    const all = new Set<number>();
    for (const s of sets) for (const id of s) all.add(id);
    return all;
}

/** Whether a name is in a function named `test...`, at any depth. */
function inTest(node: ParseNode): boolean {
    for (let n = ParseTreeUtils.getEnclosingFunction(node); n; n = ParseTreeUtils.getEnclosingFunction(n)) {
        if (n.d.name.d.value.startsWith('test')) return true;
    }
    return false;
}

/** Whether a function's every parameter and its return are annotated; a method's `self` or `cls` needs none. */
function annotated(node: FunctionNode): boolean {
    const method =
        node.parent?.parent?.nodeType === ParseNodeType.Class &&
        !node.d.decorators.some((d) => d.d.expr.nodeType === ParseNodeType.Name && d.d.expr.d.value === 'staticmethod');
    return (
        (!!node.d.returnAnnotation || !!node.d.funcAnnotationComment) &&
        node.d.params.every(
            (p, i) => !p.d.name || (method && i === 0) || !!p.d.annotation || !!p.d.annotationComment,
        )
    );
}

/** Where a compound statement's header ends, its colon included; undefined for any other node. */
function headerEnd(node: ParseNode): number | undefined {
    switch (node.nodeType) {
        case ParseNodeType.Function:
        case ParseNodeType.Class:
        case ParseNodeType.With:
        case ParseNodeType.Case:
            return node.d.suite.start + 1;
        case ParseNodeType.If:
            return node.d.ifSuite.start + 1;
        case ParseNodeType.While:
            return node.d.whileSuite.start + 1;
        case ParseNodeType.For:
            return node.d.forSuite.start + 1;
        case ParseNodeType.Try:
            return node.d.trySuite.start + 1;
        case ParseNodeType.Except:
            return node.d.exceptSuite.start + 1;
        case ParseNodeType.Match:
            return node.d.cases[0]?.start ?? node.start + node.length;
        default:
            return undefined;
    }
}

/** The statement holding a node: a simple statement whole, or the header of a compound one (an `elif` its own). */
function statementOf(node: ParseNode): { node: ParseNode; start: number; end: number } {
    let child: ParseNode | undefined;
    for (let n: ParseNode | undefined = node; n; child = n, n = n.parent) {
        const end = headerEnd(n);
        if (end !== undefined && (!child || child.start < end)) return { node: n, start: n.start, end };
        if (n.parent?.nodeType === ParseNodeType.StatementList) return { node: n, start: n.start, end: n.start + n.length };
    }
    return { node, start: node.start, end: node.start + node.length };
}

/** Literals plainly themselves, which form no class of equal literals. */
const PLAIN: ReadonlySet<string> = new Set(['int 0', 'int -0', 'int 1', 'int -1', 'str ""']);

/** A literal at `node`: the expression it stands as (a number with its sign), its type and value as a key, and its
 * value as Python writes it. A string expression standing as a statement (a docstring) is none. */
function literalOf(node: ParseNode): { key: string; display: string; expr: ExpressionNode } | undefined {
    if (node.nodeType === ParseNodeType.Number) {
        const parent = node.parent;
        const signed =
            parent?.nodeType === ParseNodeType.UnaryOperation &&
            (parent.d.operator === OperatorType.Subtract || parent.d.operator === OperatorType.Add);
        const sign = signed && parent.d.operator === OperatorType.Subtract ? '-' : '';
        const type = node.d.isImaginary ? 'complex' : node.d.isInteger ? 'int' : 'float';
        const whole = type === 'float' && Number.isInteger(node.d.value) ? '.0' : '';
        const display = `${sign}${String(node.d.value)}${whole}${node.d.isImaginary ? 'j' : ''}`;
        return { key: `${type} ${display}`, display, expr: signed ? parent : node };
    }
    if (
        node.nodeType === ParseNodeType.StringList &&
        node.parent?.nodeType !== ParseNodeType.StatementList &&
        node.d.strings.every((s) => s.nodeType === ParseNodeType.String)
    ) {
        const bytes = node.d.strings.some((s) => s.d.token.flags & StringTokenFlags.Bytes);
        const value = JSON.stringify(node.d.strings.map((s) => s.d.value).join(''));
        const display = `${bytes ? 'b' : ''}${value}`;
        return { key: `${bytes ? 'bytes' : 'str'} ${value}`, display, expr: node };
    }
    return undefined;
}

/** Whether a literal is in a type: an annotation, a `Literal[...]`, a `type` statement. */
function inType(expr: ExpressionNode, nodeInfo: AnalyzerNodeInfo.AnalyzerNodeInfoReader): boolean {
    if (ParseTreeUtils.isWithinTypeAnnotation(expr, false, nodeInfo)) return true;
    for (let child: ParseNode = expr, n = expr.parent; n; child = n, n = n.parent) {
        if (n.nodeType === ParseNodeType.TypeAlias) return true;
        if (n.nodeType === ParseNodeType.Index && child !== n.d.leftExpr) {
            const left = n.d.leftExpr;
            const name = left.nodeType === ParseNodeType.MemberAccess ? left.d.member : left;
            if (name.nodeType === ParseNodeType.Name && name.d.value === 'Literal') return true;
        }
    }
    return false;
}

/** Whether a string literal is a key: a subscript, a dict display's key, or the name `getattr`, `setattr` or
 * `hasattr` is given. */
function isKey(expr: ExpressionNode): boolean {
    if (expr.nodeType !== ParseNodeType.StringList) return false;
    const parent = expr.parent;
    if (parent?.nodeType === ParseNodeType.DictionaryKeyEntry) return parent.d.keyExpr === expr;
    if (parent?.nodeType !== ParseNodeType.Argument) return false;
    const holder = parent.parent;
    if (holder?.nodeType === ParseNodeType.Index) return true;
    if (holder?.nodeType !== ParseNodeType.Call) return false;
    const callee = holder.d.leftExpr;
    return (
        callee.nodeType === ParseNodeType.Name &&
        ['getattr', 'setattr', 'hasattr'].includes(callee.d.value) &&
        holder.d.args[1] === parent
    );
}

/** A value a case analysis tests: a literal, by `literalOf`'s key, or an enum's member, by its enum's full name. */
interface Tested {
    readonly key: string;
    readonly display: string;
    readonly enum?: string;
}

function valueOf(
    expr: ExpressionNode,
    evaluator: CheckedPackage['evaluator'],
): Tested | undefined {
    const literal = literalOf(expr.nodeType === ParseNodeType.UnaryOperation ? expr.d.expr : expr);
    if (literal) return { key: literal.key, display: literal.display };
    if (expr.nodeType !== ParseNodeType.MemberAccess && expr.nodeType !== ParseNodeType.Name) return undefined;
    const type = evaluator.getType(expr);
    if (!type || !isClassInstance(type) || !(type.priv.literalValue instanceof EnumLiteral)) return undefined;
    const member = type.priv.literalValue;
    return { key: member.getName(), display: member.getName(), enum: member.classType.shared.fullName };
}

/** One case analysis: the values it tests, each with the nodes testing it, and the enums whose members it tests. */
interface Analysis {
    readonly owner: ParseNode;
    readonly values: ReadonlyMap<string, { display: string; member: boolean; nodes: ExpressionNode[] }>;
    readonly enums: ReadonlyMap<string, ExpressionNode[]>;
}

/** Each case analysis of a module that tests two values or more: an `if`/`elif` chain, by the operands of its `==`,
 * `!=`, `is`, `is not`, `in` and `not in`, or a `match`, by its patterns' literals and values. */
function caseAnalyses(tree: ModuleNode, valueOf: (expr: ExpressionNode) => Tested | undefined): Analysis[] {
    const found: Analysis[] = [];
    const analysis = (node: ParseNode, tests: readonly ParseNode[]) => {
        const values = new Map<string, { display: string; member: boolean; nodes: ExpressionNode[] }>();
        const enums = new Map<string, ExpressionNode[]>();
        const add = (expr: ExpressionNode) => {
            const v = valueOf(expr);
            if (!v) return;
            const at = values.get(v.key) ?? { display: v.display, member: !!v.enum, nodes: [] };
            at.nodes.push(expr);
            values.set(v.key, at);
            if (v.enum) enums.set(v.enum, [...(enums.get(v.enum) ?? []), expr]);
        };
        for (const test of tests) {
            new (class extends ParseTreeWalker {
                override visitLambda(_: LambdaNode): boolean {
                    return false;
                }
                override visitBinaryOperation(b: BinaryOperationNode): boolean {
                    if (COMPARES.has(b.d.operator)) {
                        add(b.d.leftExpr);
                        add(b.d.rightExpr);
                    }
                    const right = b.d.rightExpr;
                    if (
                        (b.d.operator === OperatorType.In || b.d.operator === OperatorType.NotIn) &&
                        (right.nodeType === ParseNodeType.Tuple ||
                            right.nodeType === ParseNodeType.List ||
                            right.nodeType === ParseNodeType.Set)
                    ) {
                        for (const item of right.d.items) add(item);
                    }
                    return true;
                }
                override visitPatternLiteral(p: PatternLiteralNode): boolean {
                    add(p.d.expr);
                    return false;
                }
                override visitPatternValue(p: PatternValueNode): boolean {
                    add(p.d.expr);
                    return false;
                }
            })().walk(test);
        }
        if (values.size >= 2) {
            found.push({ owner: ParseTreeUtils.getEnclosingFunction(node) ?? tree, values, enums });
        }
    };
    new (class extends ParseTreeWalker {
        override visitIf(node: IfNode): boolean {
            const parent = node.parent;
            if (parent?.nodeType === ParseNodeType.If && parent.d.elseSuite === node) return true;
            const tests: ParseNode[] = [];
            for (let n: ParseNode | undefined = node; n?.nodeType === ParseNodeType.If; n = n.d.elseSuite) {
                tests.push(n.d.testExpr);
            }
            analysis(node, tests);
            return true;
        }
        override visitMatch(node: MatchNode): boolean {
            analysis(
                node,
                node.d.cases.map((c) => c.d.pattern),
            );
            return true;
        }
    })().walk(tree);
    return found;
}

const COMPARES: ReadonlySet<OperatorType> = new Set([
    OperatorType.Equals,
    OperatorType.NotEquals,
    OperatorType.Is,
    OperatorType.IsNot,
]);

/** The classes of two analyses or more joined by being parallel: in different functions, with two values in common
 * or an enum. */
function parallel(analyses: readonly Analysis[]): Analysis[][] {
    const parent = analyses.map((_, i) => i);
    const find = (i: number): number => (parent[i] === i ? i : (parent[i] = find(parent[i]!)));
    analyses.forEach((a, i) =>
        analyses.forEach((b, j) => {
            if (j <= i || a.owner === b.owner) return;
            const common = [...a.values.keys()].filter((k) => b.values.has(k)).length;
            if (common >= 2 || [...a.enums.keys()].some((e) => b.enums.has(e))) parent[find(j)] = find(i);
        }),
    );
    const groups = new Map<number, Analysis[]>();
    analyses.forEach((a, i) => groups.set(find(i), [...(groups.get(find(i)) ?? []), a]));
    return [...groups.values()].filter((g) => g.length >= 2);
}
