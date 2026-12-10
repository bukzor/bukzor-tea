import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { judge } from './calibrate';
import type { Row } from './columns';
import { compare } from './compare';
import { USAGE, formatCalibration, formatComparison, formatScore, main } from './main';
import type { Pair, Side } from './pairs';
import { Poly } from './poly';

/** The expected lines are what `measure/scorer/__main__.py`'s namesakes print for the same rows. */

function row(qualname: string, score: number, paths = 0, names = 0): Row {
    return {
        qualname,
        columns: Object.fromEntries(
            Object.entries({ paths, self_writes: 0, branches: 0, objects: 0, self_reads: 0, names }).map(([k, v]) => [
                k,
                Poly.of(v),
            ]),
        ),
        score: Poly.of(score),
    };
}

const ROWS = [row('m.b', 4, 3, 1), row('m.a', 12, 12, 0), row('m.c', 4, 1, 3)];

describe('formatScore', () => {
    it('prints a row per part, heaviest first, then by qualname, each column aligned under its name', () => {
        assert.deepEqual(
            [...formatScore(ROWS)],
            [
                'score  paths  self_writes  branches  objects  self_reads  names  part',
                '   12     12            0         0        0           0      0  m.a',
                '    4      3            0         0        0           0      1  m.b',
                '    4      1            0         0        0           0      3  m.c',
                'parts=3 total=20 heaviest=12 m.a',
            ],
        );
    });

    it('prints no columns for no parts', () => {
        assert.deepEqual([...formatScore([])], ['score  part', 'parts=0 total=0 heaviest=none']);
    });
});

describe('formatComparison', () => {
    it('prints each change signed and aligned, the totals, the heaviest parts, and the flag', () => {
        const after = [row('m.a', 12), row('m.b', 1), row('m.d', 104)];
        assert.deepEqual(
            [...formatComparison(compare(ROWS, after))],
            [
                '  old    new  delta  part',
                '         104   +104  m.d',
                '    4            -4  m.c',
                '    4      1     -3  m.b',
                'total 20 -> 117 (+97)',
                'heaviest=12 m.a -> heaviest=104 m.d',
                'FLAG: score moved between parts; the heaviest part is no lighter',
            ],
        );
    });

    it('prints no change, a zero signed, and no heaviest part, for two empty trees', () => {
        assert.deepEqual(
            [...formatComparison(compare([], []))],
            ['  old    new  delta  part', 'total 0 -> 0 (+0)', 'heaviest=none -> heaviest=none'],
        );
    });
});

describe('formatCalibration', () => {
    function pair(id: string, simpler: Side): Pair {
        const [before, after] = ['a'.repeat(40), 'b'.repeat(40)];
        return { id, before, after, path: 'x', simpler, words: 'w', recordedIn: 'r', status: 'open', note: 'n' };
    }

    it('prints per pair each measure at both revisions, marked where it ranks rightly; then the tally', () => {
        const judgments = [
            judge(pair('012-x', 'after'), ROWS, ROWS.slice(0, 1)),
            judge(pair('022-y', 'before'), ROWS.slice(0, 1), ROWS),
        ];
        assert.deepEqual(
            [...formatCalibration(judgments)],
            [
                '012-x  (simpler: after)',
                '  +        paths      16 ->      3',
                '  -  self_writes       0 ->      0',
                '  -     branches       0 ->      0',
                '  -      objects       0 ->      0',
                '  -   self_reads       0 ->      0',
                '  +        names       4 ->      1',
                '  +        score      20 ->      4',
                '  +     heaviest      12 ->      4',
                '022-y  (simpler: before)',
                '  +        paths       3 ->     16',
                '  -  self_writes       0 ->      0',
                '  -     branches       0 ->      0',
                '  -      objects       0 ->      0',
                '  -   self_reads       0 ->      0',
                '  +        names       1 ->      4',
                '  +        score       4 ->     20',
                '  +     heaviest       4 ->     12',
                'rightly ranked, of 2 pairs:',
                '         paths  2',
                '   self_writes  0',
                '      branches  0',
                '       objects  0',
                '    self_reads  0',
                '         names  2',
                '         score  2',
                '      heaviest  2',
            ],
        );
    });
});

describe('main', () => {
    it('refuses what is no command, with the usage', async () => {
        for (const argv of [[], ['score'], ['score', 'a', 'b'], ['compare', 'a'], ['calibrate', 'a', 'b'], ['x']]) {
            await assert.rejects(main(argv, '.'), (error: Error) => error.message === USAGE, argv.join(' '));
        }
    });
});
