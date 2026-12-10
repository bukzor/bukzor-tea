/** Two trees' rows, compared part by part. */

import type { Row } from './columns';
import { Poly } from './poly';

/** A part's score in the old tree and the new, `undefined` where it is absent; and how much it rose. */
export interface Change {
    readonly qualname: string;
    readonly old: Poly | undefined;
    readonly new: Poly | undefined;
    readonly delta: Poly;
}

/**
 * Each part whose score changed, was added or was removed, largest change first as the units grow (`Poly.order`);
 * each tree's total and heaviest part; and `shifted`: score moved between parts (some part rose or was added, some fell
 * or was removed, at some value of the units) while the heaviest part did not get lighter at every value.
 */
export interface Comparison {
    readonly changes: readonly Change[];
    readonly oldTotal: Poly;
    readonly newTotal: Poly;
    readonly oldHeaviest: Row | undefined;
    readonly newHeaviest: Row | undefined;
    readonly shifted: boolean;
}

/** The part with the highest score as the units grow (`Poly.order`); of equals, the first by qualname. */
export function heaviest(rows: Iterable<Row>): Row | undefined {
    let top: Row | undefined;
    for (const row of rows) {
        const order = top ? Poly.order(row.score, top.score) : 1;
        if (order > 0 || (order === 0 && row.qualname < top!.qualname)) top = row;
    }
    return top;
}

/** Rows of one qualname (a redefinition, a property's setter) count as one part, their scores summed. */
export function compare(oldRows: Iterable<Row>, newRows: Iterable<Row>): Comparison {
    const [old, new_] = [[...oldRows], [...newRows]];
    const [before, after] = [byQualname(old), byQualname(new_)];
    const changes = [...new Set([...before.keys(), ...after.keys()])]
        .filter(
            (name) => !before.has(name) || !after.has(name) || before.get(name)!.compare(after.get(name)!) !== 'equal',
        )
        .map((qualname) => {
            const [o, n] = [before.get(qualname), after.get(qualname)];
            return { qualname, old: o, new: n, delta: (n ?? Poly.ZERO).minus(o ?? Poly.ZERO) };
        })
        .sort((a, b) => Poly.order(size(b.delta), size(a.delta)) || (a.qualname < b.qualname ? -1 : 1));
    const [oldTop, newTop] = [heaviest(old), heaviest(new_)];
    const rose = changes.some((change) => !['less', 'equal'].includes(change.delta.compare(Poly.ZERO)));
    const fell = changes.some((change) => !['greater', 'equal'].includes(change.delta.compare(Poly.ZERO)));
    const lighter = (newTop?.score ?? Poly.ZERO).compare(oldTop?.score ?? Poly.ZERO) === 'less';
    return {
        changes,
        oldTotal: sum(before.values()),
        newTotal: sum(after.values()),
        oldHeaviest: oldTop,
        newHeaviest: newTop,
        shifted: rose && fell && !lighter,
    };
}

function byQualname(rows: Iterable<Row>): Map<string, Poly> {
    const scores = new Map<string, Poly>();
    for (const row of rows) scores.set(row.qualname, (scores.get(row.qualname) ?? Poly.ZERO).plus(row.score));
    return scores;
}

export function sum(values: Iterable<Poly>): Poly {
    let total = Poly.ZERO;
    for (const value of values) total = total.plus(value);
    return total;
}

/** Its size as the units grow: itself, or its negation where it falls. */
function size(delta: Poly): Poly {
    return Poly.order(delta, Poly.ZERO) < 0 ? Poly.ZERO.minus(delta) : delta;
}
