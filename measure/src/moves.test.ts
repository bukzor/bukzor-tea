/**
 * The scorer's agreement with the moves of a change of presentation (`../.claude/moves.md`): each pair of
 * `../test/examples/moves/<move>/<slug>/`, a move applied well (`good` in its slug) or badly (`bad`), and the side a
 * knowledgeable reader finds simpler, `after` where the move was applied well, else `before`. The simpler side must
 * have the lower total, its rows summed as `properties.test.ts` totals them.
 */

import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { score } from './score';
import { withTree } from './trees';

const MOVES = path.resolve(__dirname, '../test/examples/moves');

/** Each pair, by its path under `MOVES`: a directory holding `before/` and `after/`. */
const PAIRS = (fs.readdirSync(MOVES, { recursive: true, encoding: 'utf8' }) as string[])
    .filter((file) => path.basename(file) === 'before')
    .map((file) => path.dirname(file))
    .sort();

/**
 * Each pair the scorer ranks wrongly today, by why: the totals, and what the model misses (`../README.md`, "What
 * counts as simpler"). Its comparison runs, but as a todo, so the count of todos is the distance to the end state.
 */
const DISAGREE: Readonly<Record<string, string>> = {
    'degrees/good-restated-to-checked':
        '19 = 19: the check costs a part naming each field; the readers each name one field fewer, and their own versions of the rule tell nothing apart',
    'degrees/good-checked-to-localized':
        '19 < 23: the one statement costs a part naming the fields, the colours and their kind; each reader names it in place of a field, at the same cost',
    'drop-or-defer/defer-good-combined-flags':
        '10 = 10: both tell apart the same four cases; the loop over a group of letters around them costs nothing, nor does `or next(args)`',
    'lift-or-lower/lift-bad-stripping':
        '10 = 10: a comprehension tells nothing apart and `str.strip` is no name of the package; the rule restated in each reader is unseen',
    're-represent/bad-config-as-tuple':
        '21 > 12: each field read was a name, and an index names nothing; which field an index means is unseen',
    're-represent/bad-player-as-index':
        '11 > 9: the conditionals gone are seen; an `assert` tells nothing apart, so the rule asserted in each function is unseen',
};

/** The total of a case's rows. */
async function total(side: string): Promise<number> {
    const rows = await withTree(path.join(MOVES, side, 'pkg'), MOVES, score);
    return rows.reduce((sum, row) => sum + row.score, 0);
}

describe('the simpler side of each move has the lower total', () => {
    it('finds the pairs, each applied well or badly', () => {
        assert.ok(PAIRS.length, MOVES);
        for (const pair of PAIRS) assert.ok(/\b(good|bad)\b/.test(path.basename(pair)), pair);
    });

    it('marks as disagreeing only pairs that exist', () => {
        assert.deepEqual(
            Object.keys(DISAGREE).filter((pair) => !PAIRS.includes(pair)),
            [],
        );
    });

    for (const pair of PAIRS) {
        it(pair, { todo: DISAGREE[pair] }, async () => {
            const [before, after] = [await total(path.join(pair, 'before')), await total(path.join(pair, 'after'))];
            const good = /\bgood\b/.test(path.basename(pair));
            const [simpler, other] = good ? [after, before] : [before, after];
            assert.ok(simpler < other, `before ${before}, after ${after}; the ${good ? 'after' : 'before'} is simpler`);
        });
    }
});
