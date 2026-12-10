/**
 * A type's width (WIDTH_TABLE, UNIT_WIDTHS in `../claims.md`): the entropy in bits of the maximum-entropy distribution
 * over its values, given what the type says, a polynomial in the units (`./poly`).
 */

import { DeclarationType } from '#pyright/analyzer/declaration';
import type { TypeEvaluator } from '#pyright/analyzer/typeEvaluatorTypes';
import { enumerateLiteralsForType } from '#pyright/analyzer/typeGuards';
import { isNoneInstance, isTupleClass, isUnboundedTupleClass } from '#pyright/analyzer/typeUtils';
import {
    ClassType,
    type Type,
    isAnyOrUnknown,
    isClass,
    isClassInstance,
    isTypeVar,
    isUnion,
} from '#pyright/analyzer/types';

import { Poly } from './poly';

/**
 * The width of a value of `type`, or undefined for the cap, a type that says nothing of its values (`object`, `Any`,
 * an unannotated parameter the checker infers nothing for, a callable, a class outside the package the table does not
 * list): the caller prices it at the largest width of the package. `inside` says whether a class is the package's.
 *
 * - A type parameter, `None`, a literal: 0. A recursive alias's recursion is a type parameter to the checker, so 0 too,
 *   an underestimate.
 * - `bool`, an enum of k members: log2 k; `float` 64, `complex` 128.
 * - An unbounded type, its unit times its element's width: `int` is `bits(int)`; `str` 7 `len(str)`, printable
 *   characters; `bytes` 8 `len(bytes)`; a container outside the package, `len(list)`, `len(dict)`, ..., one unit per
 *   class, times the sum of its type arguments' widths; `tuple[T, ...]` is `len(tuple)` times `T`'s.
 * - A product, the sum: a fixed tuple's elements, a class of the package's typed fields, its bases' included. A class
 *   whose fields reach itself again counts 0 there.
 * - A union: log2 of the sum of 2^width over its members of constant width (`bool | None` is log2 3, a `Literal` of k
 *   is log2 k), plus the sum of the rest (UNION_SUM).
 */
export function width(type: Type, evaluator: TypeEvaluator, inside: (cls: ClassType) => boolean): Poly | undefined {
    const within = new Set<string>();
    const of = (type: Type): Poly | undefined => {
        if (isTypeVar(type) || isNoneInstance(type)) return Poly.ZERO;
        if (isAnyOrUnknown(type)) return undefined;
        if (isUnion(type)) return union(type.priv.subtypes.map(of));
        if (!isClassInstance(type)) return undefined;
        if (type.priv.literalValue !== undefined) return Poly.ZERO;
        const literals = enumerateLiteralsForType(evaluator, type);
        if (literals) return Poly.of(Math.log2(Math.max(literals.length, 1)));
        const unit = UNBOUNDED.get(type.shared.name);
        if (unit && ClassType.isBuiltIn(type)) return unit;
        const fixed = FIXED.get(type.shared.name);
        if (fixed !== undefined && ClassType.isBuiltIn(type)) return Poly.of(fixed);
        if (isTupleClass(type) && type.priv.tupleTypeArgs) {
            const elements = sum(type.priv.tupleTypeArgs.map((arg) => of(arg.type)));
            return isUnboundedTupleClass(type) ? elements?.times(Poly.unit('len(tuple)')) : elements;
        }
        if (inside(type)) return fields(type);
        const args = type.priv.typeArgs;
        if (!args?.length) return undefined;
        return sum(args.map(of))?.times(Poly.unit(`len(${type.shared.name})`));
    };
    const fields = (cls: ClassType): Poly | undefined => {
        const key = cls.shared.fullName;
        if (within.has(key)) return Poly.ZERO;
        within.add(key);
        const found: (Poly | undefined)[] = [];
        for (const base of cls.shared.mro) {
            if (!isClass(base) || !inside(base)) continue;
            ClassType.getSymbolTable(base).forEach((symbol) => {
                if (symbol.isIgnoredForProtocolMatch() || symbol.isClassVar() || !symbol.hasTypedDeclarations()) return;
                const decls = symbol.getDeclarations();
                if (!decls.length || !decls.every((decl) => decl.type === DeclarationType.Variable)) return;
                found.push(of(evaluator.getEffectiveTypeOfSymbol(symbol)));
            });
        }
        within.delete(key);
        return sum(found);
    };
    return of(type);
}

/** The cap: the largest of `widths`, coefficient by coefficient, those that are the cap themselves aside. */
export function cap(widths: Iterable<Poly | undefined>): Poly {
    return Poly.max([...widths].filter((w): w is Poly => w !== undefined));
}

const UNBOUNDED: ReadonlyMap<string, Poly> = new Map([
    ['int', Poly.unit('bits(int)')],
    ['str', Poly.unit('len(str)').times(Poly.of(7))],
    ['bytes', Poly.unit('len(bytes)').times(Poly.of(8))],
]);

const FIXED: ReadonlyMap<string, number> = new Map([
    ['float', 64],
    ['complex', 128],
]);

function sum(widths: readonly (Poly | undefined)[]): Poly | undefined {
    return widths.some((w) => w === undefined) ? undefined : widths.reduce<Poly>((a, b) => a.plus(b!), Poly.ZERO);
}

/** Members of constant width combine as log2 of the sum of 2^width; the rest add (UNION_SUM). */
function union(widths: readonly (Poly | undefined)[]): Poly | undefined {
    if (widths.some((w) => w === undefined)) return undefined;
    const constant = widths.filter((w) => w!.isConstant()).map((w) => w!.constant);
    const rest = widths.filter((w) => !w!.isConstant());
    const head = constant.length ? Poly.of(Math.log2(constant.reduce((s, c) => s + 2 ** c, 0))) : Poly.ZERO;
    return rest.reduce<Poly>((a, b) => a.plus(b!), head);
}
