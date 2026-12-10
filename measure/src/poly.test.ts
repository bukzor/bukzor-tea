import assert from 'node:assert/strict';
import { describe, it } from 'node:test';

import { Poly } from './poly';

const STR = Poly.unit('len(str)');
const INT = Poly.unit('bits(int)');

describe('Poly.compare: by the signs of the difference, every unit at least 0', () => {
    it('decides where every coefficient of the difference shares a sign, a negative constant included', () => {
        assert.equal(STR.times(Poly.of(7)).minus(Poly.of(1)).compare(Poly.of(-2)), 'greater');
        assert.equal(Poly.of(3).compare(STR.plus(Poly.of(4))), 'less');
        assert.equal(STR.plus(Poly.of(1)).compare(Poly.of(1).plus(STR)), 'equal');
    });

    it('is mixed where the signs differ', () => {
        assert.equal(STR.times(Poly.of(7)).minus(Poly.of(1)).compare(Poly.of(20)), 'mixed');
        assert.equal(STR.compare(INT), 'mixed');
    });

    it('takes a difference under the tolerance as equal', () => {
        assert.equal(Poly.of(0.1).plus(Poly.of(0.2)).compare(Poly.of(0.3)), 'equal');
    });
});

describe('Poly.turn: where a mixed comparison turns', () => {
    it('gives the point for one unit whose coefficients change sign once', () => {
        assert.match(STR.times(Poly.of(7)).minus(Poly.of(1)).turn(Poly.of(20)), /turns at len\(str\) = 3$/);
    });

    it('gives only the difference where the turn is no single point', () => {
        const square = STR.minus(Poly.of(1)).times(STR.minus(Poly.of(1)));
        assert.match(square.turn(Poly.ZERO), /changes sign$/);
        assert.match(STR.turn(INT), /changes sign$/);
    });
});

describe('Poly.order: a total order, as the units grow', () => {
    it('agrees with compare wherever compare decides', () => {
        assert.ok(Poly.order(STR, Poly.of(100)) > 0);
        assert.ok(Poly.order(Poly.of(2), Poly.of(3)) < 0);
        assert.equal(Poly.order(STR, STR), 0);
    });
});

describe('Poly.toJSON and fromJSON', () => {
    it('keeps a constant a number, and round-trips the rest', () => {
        assert.equal(Poly.of(4).toJSON(), 4);
        const p = STR.times(INT).plus(Poly.of(-1));
        assert.deepEqual(p.toJSON(), { 'bits(int)·len(str)': 1, '1': -1 });
        assert.equal(Poly.fromJSON(p.toJSON()).compare(p), 'equal');
    });
});

describe('Poly.max', () => {
    it('takes the largest coefficient of each monomial', () => {
        const largest = Poly.max([STR.times(Poly.of(7)), INT.plus(Poly.of(64)), Poly.of(1)]);
        assert.equal(String(largest), 'bits(int) + 7 len(str) + 64');
    });
});
