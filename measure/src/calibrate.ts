/** How the measures rank the labelled pairs. */

import type { Row } from './columns';
import { heaviest, sum } from './compare';
import type { Pair } from './pairs';
import { Poly } from './poly';

/** A pair's measures at each revision, and the side the owner judged simpler. */
export interface Judgment {
    readonly pair: Pair;
    readonly before: Readonly<Record<string, Poly>>;
    readonly after: Readonly<Record<string, Poly>>;
}

/** Per measure, whether it ranks the pair in the owner's direction: the simpler side lower at every value of the
 * units (`Poly.compare`). A tie is not right, nor is a mixed comparison. */
export function right(judgment: Judgment): Record<string, boolean> {
    const [simpler, other] =
        judgment.pair.simpler === 'before' ? [judgment.before, judgment.after] : [judgment.after, judgment.before];
    return Object.fromEntries(
        Object.entries(simpler).map(([name, value]) => [name, value.compare(measure(other, name)) === 'less']),
    );
}

/** A tree's measures: each column summed over its parts, `score` the total, and `heaviest` the heaviest part's
 * score. */
export function measures(rows: Iterable<Row>): Record<string, Poly> {
    const all = [...rows];
    const totals: Record<string, Poly> = {};
    for (const row of all) {
        for (const [name, value] of Object.entries(row.columns)) totals[name] = (totals[name] ?? Poly.ZERO).plus(value);
    }
    totals.score = sum(all.map((row) => row.score));
    totals.heaviest = heaviest(all)?.score ?? Poly.ZERO;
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
export function measure(measures: Readonly<Record<string, Poly>>, name: string): Poly {
    const value = measures[name];
    if (value === undefined) throw new Error(`no measure ${name}`);
    return value;
}
