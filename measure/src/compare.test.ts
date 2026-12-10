import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import type { Row } from './columns';
import { compare, heaviest } from './compare';
import { Poly } from './poly';

function rows(scores: Record<string, number>): Row[] {
    return Object.entries(scores).map(([qualname, score]) => ({ qualname, columns: {}, score: Poly.of(score) }));
}

/** Each change with its scores as numbers. */
function plain(changes: Iterable<{ qualname: string; old?: Poly; new?: Poly; delta: Poly }>) {
    return [...changes].map((c) => ({ ...c, old: c.old?.constant, new: c.new?.constant, delta: c.delta.constant }));
}

describe('heaviest', () => {
    it('takes the highest score', () => {
        assert.deepEqual(heaviest(rows({ a: 1, b: 3, c: 2 })), { qualname: 'b', columns: {}, score: Poly.of(3) });
    });

    it('breaks a tie by qualname', () => {
        assert.deepEqual(heaviest(rows({ b: 3, a: 3 })), { qualname: 'a', columns: {}, score: Poly.of(3) });
    });

    it('is undefined for no parts', () => {
        assert.equal(heaviest([]), undefined);
    });
});

describe('compare', () => {
    it('lists only the parts that changed, each with its delta', () => {
        const result = compare(rows({ a: 1, b: 2, c: 3 }), rows({ a: 1, b: 5, d: 4 }));
        assert.deepEqual(
            new Set(plain(result.changes)),
            new Set([
                { qualname: 'd', old: undefined, new: 4, delta: 4 },
                { qualname: 'b', old: 2, new: 5, delta: 3 },
                { qualname: 'c', old: 3, new: undefined, delta: -3 },
            ]),
        );
    });

    it('orders the changes largest first, then by qualname', () => {
        const result = compare(rows({ a: 1, b: 9, c: 1 }), rows({ a: 2, b: 1, c: 2 }));
        assert.deepEqual(
            result.changes.map((c) => c.qualname),
            ['b', 'a', 'c'],
        );
    });

    it('sums a qualname defined twice', () => {
        const old: Row[] = [
            { qualname: 'a', columns: {}, score: Poly.of(1) },
            { qualname: 'a', columns: {}, score: Poly.of(2) },
        ];
        assert.deepEqual(compare(old, rows({ a: 3 })).changes, []);
    });

    it('totals each side', () => {
        const result = compare(rows({ a: 1, b: 2 }), rows({ a: 4 }));
        assert.deepEqual([result.oldTotal, result.newTotal], [Poly.of(3), Poly.of(4)]);
    });
});

describe('the flag: score moved between parts while the heaviest part did not get lighter', () => {
    it('flags a shift that leaves the heaviest as heavy', () => {
        assert.ok(compare(rows({ a: 9, b: 2, c: 3 }), rows({ a: 9, b: 1, c: 4 })).shifted);
    });

    it('counts an added part as rising', () => {
        assert.ok(compare(rows({ a: 9, b: 4 }), rows({ a: 9, b: 2, c: 2 })).shifted);
    });

    it('counts a removed part as falling', () => {
        assert.ok(compare(rows({ a: 9, b: 2, c: 2 }), rows({ a: 9, b: 4 })).shifted);
    });

    it('does not flag when the heaviest got lighter', () => {
        assert.ok(!compare(rows({ a: 9, b: 2 }), rows({ a: 5, b: 6 })).shifted);
    });

    it('does not flag when nothing fell', () => {
        assert.ok(!compare(rows({ a: 9, b: 2 }), rows({ a: 9, b: 3 })).shifted);
    });

    it('does not flag when nothing rose', () => {
        assert.ok(!compare(rows({ a: 9, b: 2 }), rows({ a: 9, b: 1 })).shifted);
    });
});
