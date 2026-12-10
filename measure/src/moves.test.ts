/**
 * The scorer's agreement with the moves of a change of presentation (`../.claude/moves.md`): each pair of
 * `../test/examples/moves/<move>/<slug>/`, a move applied well (`good` in its slug) or badly (`bad`), and the side a
 * knowledgeable reader finds simpler, `after` where the move was applied well, else `before`. The simpler side must
 * have the lower total, its rows summed as `properties.test.ts` totals them, at every value of the units
 * (`Poly.compare`): a pair whose comparison is mixed is a miss, its reason saying where it turns. A pair under `equal/`
 * is a tie, two sides a knowledgeable reader calls equal, which must have equal totals.
 */

import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { Poly } from './poly';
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
    'cut/good-report-flag': '20 = 20: the two functions cut from `report` each repeat its three lookups, 6 against 3',
    're-represent/bad-config-as-tuple':
        '22 = 22: each index is a lookup, one for one with the field reads it replaced; which field an index means is unseen',
    'degrees/bad-localized-constant-restated':
        '6 → 3: a named constant costs a name in each reader, and the literal it restates nothing',
    'drop-or-defer/drop-bad-annotations':
        '13 → 5: an unannotated parameter names no class, and its attributes resolve to nothing',
    'equal/method-or-function':
        '10 → 12: a function names the class of its parameter, and the `self` of a method names none',
    'fold/bad-unrelated-into-one':
        '8 = 8: a fold of what shares nothing keeps its components, and the callers name one function, not two',
    're-represent/bad-branches-as-arithmetic': '6 → 2: a choice made by arithmetic on booleans tells nothing apart',
    're-represent/bad-dispatch-by-name':
        '15 → 13: an exporter looked up by a built string in `globals()` names nothing, a branch gone',
    're-represent/bad-enum-as-ints': '11 → 6: each enum member is a name, and each magic int none',
    're-represent/bad-functions-as-lambdas':
        '10 = 10: each lambda tells apart the cases its function did, a conditional expression counting as its `if`',
    're-represent/bad-names-as-letters': '27 = 27: names are counted, never spelled',
    're-represent/bad-record-as-dict': '14 → 6: a field read is a name, and a string key into a dict of `Any` none',
};

/** Whether a pair is a tie. */
function isTie(pair: string): boolean {
    return path.dirname(pair) === 'equal';
}

/** The total of a case's rows. */
async function total(side: string): Promise<Poly> {
    const rows = await withTree(path.join(MOVES, side, 'pkg'), MOVES, score);
    return rows.reduce((sum, row) => sum.plus(row.score), Poly.ZERO);
}

const VERDICTS = new Map<string, Promise<string | undefined>>();

/** Why the scorer ranks a pair wrongly, or `undefined` where it ranks it rightly; each pair scored once. */
function wrongly(pair: string): Promise<string | undefined> {
    let verdict = VERDICTS.get(pair);
    if (!verdict) {
        verdict = (async () => {
            const [before, after] = [await total(path.join(pair, 'before')), await total(path.join(pair, 'after'))];
            if (isTie(pair))
                return after.compare(before) === 'equal'
                    ? undefined
                    : `before ${before}, after ${after}; neither is simpler`;
            const good = /\bgood\b/.test(path.basename(pair));
            const [simpler, other] = good ? [after, before] : [before, after];
            const order = simpler.compare(other);
            const turn = order === 'mixed' ? `; ${simpler.turn(other)}` : '';
            return order === 'less'
                ? undefined
                : `before ${before}, after ${after}; the ${good ? 'after' : 'before'} is simpler${turn}`;
        })();
        VERDICTS.set(pair, verdict);
    }
    return verdict;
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

    it('marks as disagreeing only pairs it ranks wrongly', async () => {
        const rightly = [];
        for (const pair of Object.keys(DISAGREE)) if ((await wrongly(pair)) === undefined) rightly.push(pair);
        assert.deepEqual(rightly, []);
    });

    for (const pair of PAIRS) {
        it(pair, { todo: DISAGREE[pair] }, async () => {
            const why = await wrongly(pair);
            assert.ok(why === undefined, why);
        });
    }
});
