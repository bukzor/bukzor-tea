/** How the measures rank the labelled pairs. */

import type { Row } from './columns';
import { heaviest } from './compare';
import type { Pair } from './pairs';

/** A pair's measures at each revision, and the side the owner judged simpler. */
export interface Judgment {
    readonly pair: Pair;
    readonly before: Readonly<Record<string, number>>;
    readonly after: Readonly<Record<string, number>>;
}

/** Per measure, whether it ranks the pair in the owner's direction: the simpler side strictly lower. A tie is not
 * right. */
export function right(judgment: Judgment): Record<string, boolean> {
    const [simpler, other] =
        judgment.pair.simpler === 'before' ? [judgment.before, judgment.after] : [judgment.after, judgment.before];
    return Object.fromEntries(Object.entries(simpler).map(([name, value]) => [name, value < measure(other, name)]));
}

/** A tree's measures: each column summed over its parts, `score` the total, and `heaviest` the heaviest part's
 * score. */
export function measures(rows: Iterable<Row>): Record<string, number> {
    const all = [...rows];
    const totals: Record<string, number> = {};
    for (const row of all) {
        for (const [name, value] of Object.entries(row.columns)) totals[name] = (totals[name] ?? 0) + value;
    }
    totals.score = all.reduce((total, row) => total + row.score, 0);
    totals.heaviest = heaviest(all)?.score ?? 0;
    return totals;
}

export function judge(pair: Pair, before: Iterable<Row>, after: Iterable<Row>): Judgment {
    return { pair, before: measures(before), after: measures(after) };
}

/** Per measure, how many pairs it ranks rightly. */
export function tally(judgments: Iterable<Judgment>): Record<string, number> {
    const counts: Record<string, number> = {};
    for (const judgment of judgments) {
        for (const [name, isRight] of Object.entries(right(judgment))) counts[name] = (counts[name] ?? 0) + +isRight;
    }
    return counts;
}

/** A measure of one side, which the other side has too. */
export function measure(measures: Readonly<Record<string, number>>, name: string): number {
    const value = measures[name];
    if (value === undefined) throw new Error(`no measure ${name}`);
    return value;
}
