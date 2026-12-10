import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { judge, measures, right, tally } from './calibrate';
import type { Row } from './columns';
import type { Pair, Side } from './pairs';
import { Poly } from './poly';

function pair(simpler: Side): Pair {
    const sha = (c: string) => c.repeat(40);
    return {
        id: 'p',
        before: sha('a'),
        after: sha('b'),
        path: 'x',
        simpler,
        words: 'w',
        recordedIn: 'r',
        status: 'open',
        note: 'n',
    };
}

function row(qualname: string, score: number, paths: number): Row {
    return { qualname, columns: { paths: Poly.of(paths) }, score: Poly.of(score) };
}

/** Measures as numbers. */
function plain(measured: Record<string, Poly>): Record<string, number> {
    return Object.fromEntries(Object.entries(measured).map(([name, value]) => [name, value.constant]));
}

describe('measures', () => {
    it('sums each column and the score, and takes the heaviest', () => {
        assert.deepEqual(plain(measures([row('a', 5, 1), row('b', 3, 2)])), { paths: 3, score: 8, heaviest: 5 });
    });

    it('is zero for no parts', () => {
        assert.deepEqual(plain(measures([])), { score: 0, heaviest: 0 });
    });
});

describe('judge', () => {
    it('is right where the simpler side measures less', () => {
        const judgment = judge(pair('after'), [row('a', 9, 4)], [row('a', 4, 2), row('b', 4, 3)]);
        assert.deepEqual(right(judgment), { paths: false, score: true, heaviest: true });
    });

    it("reads the owner's direction from the pair", () => {
        const [before, after] = [[row('a', 1, 1)], [row('a', 2, 1)]];
        assert.ok(right(judge(pair('before'), before, after)).score);
        assert.ok(!right(judge(pair('after'), before, after)).score);
    });

    it('counts a tie as wrong', () => {
        const rows = [row('a', 1, 1)];
        assert.ok(!Object.values(right(judge(pair('after'), rows, rows))).some(Boolean));
    });
});

describe('tally', () => {
    it('counts the pairs each measure ranks rightly', () => {
        const [low, high] = [[row('a', 1, 2)], [row('a', 2, 1)]];
        const judgments = [judge(pair('after'), high, low), judge(pair('after'), low, high)];
        assert.deepEqual(tally(judgments), { paths: 1, score: 1, heaviest: 1 });
    });
});
