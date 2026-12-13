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
    .filter((file) => path.basename(file) === 'before' && fs.existsSync(path.join(MOVES, file, 'pyproject.toml')))
    .map((file) => path.dirname(file))
    .sort();

/**
 * Each pair the scorer ranks wrongly today, by why: the totals, and what the model misses (`../README.md`, "What
 * counts as simpler"). Its comparison runs, but as a todo, so the count of todos is the distance to the end state.
 */
const DISAGREE: Readonly<Record<string, string>> = {
    'cut/good-report-flag':
        '20 → 24: the two functions cut from `report` each repeat its three lookups, 6 against 3, and its `"\\n"`, a constant restated',
    'cut/good-unbundled--no-user':
        '3 = 3: a function returning two results that share nothing has a component for each, so the cut moves its paths and lookup apart unchanged; nothing prices the bundle',
    'cut/good-unbundled--user-needs-both':
        '5 → 7: the bundle costs what its two functions do, and the caller needing both names two functions and returns two elements, where it named one and passed the bundle through',
    'cut/good-untangled--2x2':
        '4 → 7: 2 × 2 cases against 2 + 2, plus the composer’s path and a name for each part; a split gains only from 3 × 4',
    'cut/good-untangled--2x3':
        '6 → 8: 2 × 3 cases against 2 + 3, plus the composer’s path and a name for each part; a split gains only from 3 × 4',
    'cut/good-untangled--3x3':
        '9 = 9: 3 × 3 cases against 3 + 3, plus the composer’s path and a name for each part, even (`properties/split-natural-3x3`)',
    'degrees/good-restated-to-localized--4-users':
        '8 → 10: each user trades the rule’s two cases for a path and a name, even, and the shared rule’s part costs its two: sharing never gains, at any count of users (2k + 2 against 2k)',
    'drop-or-defer/drop-bad-annotation--1-field':
        '3 = 3: annotated, the class and the field read are two names; unannotated, one untold fact at UNTOLD_PRICE 2',
    'drop-or-defer/drop-bad-annotation--2-fields':
        '4 → 3: annotated, the class and the two fields read are three names; unannotated, one untold fact at 2, however many fields are read',
    'equal/restated-or-shared--2-users':
        '4 → 6: as at 4 users, each user trades the rule’s two cases for a path and a name, and the shared rule’s part costs its two',
    'equal/special-or-general--2-rules':
        '6 → 5: two special rules are two parts, the general rule one; the argument each caller now chooses costs nothing',
    'lift-or-lower/lower-bad-flag--2-of-3':
        '9 = 9: the flag’s `and` costs `balance` two paths, the two the callers lose; a `bool` passed names nothing, so mixing the rule in costs what restating it did',
    're-represent/bad-dispatch-by-name':
        '15 = 15: an exporter looked up by a built string in `globals()` is one untold destination, and a branch gone',
    're-represent/bad-enum-as-ints':
        '11 → 10: each enum member is a name, and each magic int an untold fact only where tested and not 0 or 1',
    're-represent/bad-functions-as-lambdas':
        '18 = 18: each lambda tells apart the cases its function did, a conditional expression counting as its `if`; a constant once in place hides no edge',
    're-represent/bad-names-as-letters': '31 = 31: names are counted, never spelled',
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
