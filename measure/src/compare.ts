/** Two trees' rows, compared part by part. */

import type { Row } from './columns';

/** A part's score in the old tree and the new, `undefined` where it is absent; and how much it rose. */
export interface Change {
    readonly qualname: string;
    readonly old: number | undefined;
    readonly new: number | undefined;
    readonly delta: number;
}

/**
 * Each part whose score changed, was added or was removed, largest change first; each tree's total and heaviest part;
 * and `shifted`: score moved between parts (some part rose or was added, some fell or was removed) while the heaviest
 * part did not get lighter.
 */
export interface Comparison {
    readonly changes: readonly Change[];
    readonly oldTotal: number;
    readonly newTotal: number;
    readonly oldHeaviest: Row | undefined;
    readonly newHeaviest: Row | undefined;
    readonly shifted: boolean;
}

/** The part with the highest score; of equals, the first by qualname. */
export function heaviest(rows: Iterable<Row>): Row | undefined {
    let top: Row | undefined;
    for (const row of rows) {
        if (!top || row.score > top.score || (row.score === top.score && row.qualname < top.qualname)) top = row;
    }
    return top;
}

/** Rows of one qualname (a redefinition, a property's setter) count as one part, their scores summed. */
export function compare(oldRows: Iterable<Row>, newRows: Iterable<Row>): Comparison {
    const [old, new_] = [[...oldRows], [...newRows]];
    const [before, after] = [byQualname(old), byQualname(new_)];
    const changes = [...new Set([...before.keys(), ...after.keys()])]
        .filter((name) => before.get(name) !== after.get(name))
        .map((qualname) => {
            const [o, n] = [before.get(qualname), after.get(qualname)];
            return { qualname, old: o, new: n, delta: (n ?? 0) - (o ?? 0) };
        })
        .sort((a, b) => Math.abs(b.delta) - Math.abs(a.delta) || (a.qualname < b.qualname ? -1 : 1));
    const [oldTop, newTop] = [heaviest(old), heaviest(new_)];
    const rose = changes.some((change) => change.delta > 0);
    const fell = changes.some((change) => change.delta < 0);
    const lighter = (newTop?.score ?? 0) < (oldTop?.score ?? 0);
    return {
        changes,
        oldTotal: sum(before.values()),
        newTotal: sum(after.values()),
        oldHeaviest: oldTop,
        newHeaviest: newTop,
        shifted: rose && fell && !lighter,
    };
}

function byQualname(rows: Iterable<Row>): Map<string, number> {
    const scores = new Map<string, number>();
    for (const row of rows) scores.set(row.qualname, (scores.get(row.qualname) ?? 0) + row.score);
    return scores;
}

function sum(values: Iterable<number>): number {
    let total = 0;
    for (const value of values) total += value;
    return total;
}
