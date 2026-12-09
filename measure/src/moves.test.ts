/**
 * The scorer's agreement with the moves of a change of presentation (`../.claude/moves.md`): each pair of
 * `../test/examples/moves/<move>/<slug>/`, a move applied well (`good` in its slug) or badly (`bad`), and the side a
 * knowledgeable reader finds simpler, `after` where the move was applied well, else `before`. The simpler side must
 * have the lower total, its rows summed as `properties.test.ts` totals them. A pair under `equal/` is a tie, two
 * sides a knowledgeable reader calls equal, which must have equal totals.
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
    'cut/good-report-flag':
        '27 < 28: the two functions cut from `report` each repeat its lookups (`Sequence`, `str`, `append`, `sum`, `join`), 5 + 5 against 6',
    're-represent/bad-config-as-tuple':
        '28 = 28: each index is a lookup, one for one with the field reads it replaced; which field an index means is unseen',
};

/** Whether a pair is a tie. */
function isTie(pair: string): boolean {
    return path.dirname(pair) === 'equal';
}

/** The total of a case's rows. */
async function total(side: string): Promise<number> {
    const rows = await withTree(path.join(MOVES, side, 'pkg'), MOVES, score);
    return rows.reduce((sum, row) => sum + row.score, 0);
}

describe('the simpler side of each move has the lower total', () => {
    it('finds the pairs, each applied well or badly, or a tie', () => {
        assert.ok(PAIRS.length, MOVES);
        for (const pair of PAIRS) assert.ok(/\b(good|bad)\b/.test(path.basename(pair)) || isTie(pair), pair);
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
            if (isTie(pair)) return assert.equal(after, before, `before ${before}, after ${after}; neither is simpler`);
            const good = /\bgood\b/.test(path.basename(pair));
            const [simpler, other] = good ? [after, before] : [before, after];
            assert.ok(simpler < other, `before ${before}, after ${after}; the ${good ? 'after' : 'before'} is simpler`);
        });
    }
});
