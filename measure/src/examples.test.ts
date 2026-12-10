/**
 * The commands' pipeline (`withTree` then `score`, then `compare`) on each case of `../test/examples/`, against the
 * rows the Python scorer recorded there, every column but `names`: `names` differs by design, and unit 005 classifies
 * it edge by edge. A case recording a refutation of its claim is expected to give its recording, not the claim.
 */

import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { describe, it } from 'node:test';

import { type Row, UNTOLD_PRICE } from './columns';
import { compare } from './compare';
import { Poly } from './poly';
import { score } from './score';
import { withTree } from './trees';

const EXAMPLES = path.resolve(__dirname, '../test/examples');

/** Each case, by its path under `EXAMPLES`: a directory holding a `pyproject.toml` and the package `pkg`. */
const CASES = (fs.readdirSync(EXAMPLES, { recursive: true, encoding: 'utf8' }) as string[])
    .filter((file) => path.basename(file) === 'pyproject.toml')
    .map((file) => path.dirname(file))
    .sort();

/** What the Python scorer recorded: its rows, or the error it raised. */
type Recorded = readonly Row[] | { readonly error: string };

/** A row as `rows.json` holds it: each value as `Poly.toJSON` gives it. */
interface Stored {
    readonly qualname: string;
    readonly columns: Readonly<Record<string, number | Record<string, number>>>;
    readonly score: number | Record<string, number>;
}

function fromStored(item: Stored): Row {
    const columns = Object.fromEntries(Object.entries(item.columns).map(([k, v]) => [k, Poly.fromJSON(v)]));
    return { qualname: item.qualname, columns, score: Poly.fromJSON(item.score) };
}

function recorded(name: string): Recorded {
    const items = JSON.parse(fs.readFileSync(path.join(EXAMPLES, name, 'rows.json'), 'utf8')) as (Stored & {
        error?: string;
    })[];
    const [first] = items;
    return first?.error !== undefined ? { error: first.error } : items.map(fromStored);
}

/**
 * Where the TypeScript gives rows and the Python raised, by case: the rows expected, save `names`, and why. Each is a
 * defect of the Python scorer that the port does not share. Elsewhere, where the Python raised, the TypeScript raises
 * an error of the same name.
 */
const PYTHON_RAISED: Readonly<Record<string, { readonly why: string; readonly rows: readonly Stored[] }>> = {
    'regression/dead-code-after-empty-return': {
        why: 'the Python found no unit to own a `return ()` with a statement after it (KeyError)',
        rows: [
            {
                qualname: 'm.f',
                columns: { paths: 1, self_writes: 0, branches: 0, objects: 0, self_reads: 0 },
                score: 1,
            },
            {
                qualname: 'm.g',
                columns: { paths: 1, self_writes: 0, branches: 0, objects: 0, self_reads: 0 },
                score: 1,
            },
        ],
    },
};

async function scored(name: string): Promise<Row[]> {
    return withTree(path.join(EXAMPLES, name, 'pkg'), EXAMPLES, score);
}

/** A row less its `names`, `lookups`, `untold` and `contract`, which the Python never counted: the columns dropped,
 * and the score less them. */
function withoutNames(row: Row): Row {
    const {
        names = Poly.ZERO,
        lookups = Poly.ZERO,
        untold = Poly.ZERO,
        contract = Poly.ZERO,
        ...columns
    } = row.columns;
    const priced = untold.times(Poly.of(UNTOLD_PRICE));
    return {
        qualname: row.qualname,
        columns,
        score: row.score.minus(names).minus(lookups).minus(priced).minus(contract),
    };
}

describe('score, on each case of test/examples/, against its recorded rows save names', () => {
    for (const name of CASES) {
        it(name, async () => {
            const expected = recorded(name);
            const known = PYTHON_RAISED[name];
            if (known) {
                assert.deepEqual(
                    (await scored(name)).map(withoutNames),
                    known.rows.map(fromStored).map(withoutNames),
                    known.why,
                );
            } else if ('error' in expected) {
                const [kind] = expected.error.split(':');
                await assert.rejects(scored(name), (error: Error) => error.name === kind, expected.error);
            } else {
                assert.deepEqual((await scored(name)).map(withoutNames), expected.map(withoutNames));
            }
        });
    }
});

describe('compare, on each before/after pair of test/examples/, against the recorded rows save names', () => {
    const pairs = CASES.filter((name) => path.basename(name) === 'before').map((name) => path.dirname(name));

    it('finds the pairs', () => {
        assert.ok(pairs.length, EXAMPLES);
    });

    for (const pair of pairs) {
        it(pair, async () => {
            const sides = [path.join(pair, 'before'), path.join(pair, 'after')];
            const [before, after] = await Promise.all(
                sides.map(async (side) => (await scored(side)).map(withoutNames)),
            );
            const [old, new_] = sides.map((side) => {
                const rows = recorded(side);
                if ('error' in rows) throw new Error(`${side}: ${rows.error}`);
                return rows.map(withoutNames);
            });
            assert.deepEqual(compare(before!, after!), compare(old!, new_!));
        });
    }
});
