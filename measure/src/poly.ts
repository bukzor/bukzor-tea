/**
 * Polynomials in the units (POLY_SCORES, POLY_COMPARE in `../claims.md`): a width, and so a score, is a sum of
 * monomials, each a product of units left unset (`len(str)`, `bits(int)`, ...) with a real coefficient. Every unit is
 * at least 0.
 */

/** A coefficient this small is zero: widths add logarithms, so the order of a sum must not decide a tie. */
const EPSILON = 1e-9;

/** How one polynomial compares with another at every value of the units, or `mixed` where that depends on them. */
export type Order = 'less' | 'equal' | 'greater' | 'mixed';

export class Poly {
    static readonly ZERO = new Poly(new Map());

    /** Each monomial's coefficient, none zero, by the monomial: its units, sorted, joined by `·`; `''` the constant. */
    private constructor(private readonly terms: ReadonlyMap<string, number>) {}

    static of(constant: number): Poly {
        return new Poly(new Map([['', constant]])).normal();
    }

    static unit(name: string): Poly {
        return new Poly(new Map([[name, 1]]));
    }

    /** As `toJSON` gives it. */
    static fromJSON(value: number | Readonly<Record<string, number>>): Poly {
        if (typeof value === 'number') return Poly.of(value);
        return new Poly(new Map(Object.entries(value).map(([key, c]) => [key === '1' ? '' : key, c]))).normal();
    }

    /** The least polynomial, coefficient by coefficient, that is at least each of `polys` at every value of the units,
     * where their coefficients are at least 0. */
    static max(polys: Iterable<Poly>): Poly {
        const terms = new Map<string, number>();
        for (const p of polys) for (const [key, c] of p.terms) terms.set(key, Math.max(terms.get(key) ?? 0, c));
        return new Poly(terms).normal();
    }

    plus(other: Poly): Poly {
        const terms = new Map(this.terms);
        for (const [key, c] of other.terms) terms.set(key, (terms.get(key) ?? 0) + c);
        return new Poly(terms).normal();
    }

    minus(other: Poly): Poly {
        return this.plus(other.times(Poly.of(-1)));
    }

    times(other: Poly): Poly {
        const terms = new Map<string, number>();
        for (const [a, ca] of this.terms) {
            for (const [b, cb] of other.terms) {
                const key = [...units(a), ...units(b)].sort().join('·');
                terms.set(key, (terms.get(key) ?? 0) + ca * cb);
            }
        }
        return new Poly(terms).normal();
    }

    /** Its value where every unit is 0. */
    get constant(): number {
        return this.terms.get('') ?? 0;
    }

    isConstant(): boolean {
        return [...this.terms.keys()].every((key) => key === '');
    }

    /** By the sign of each coefficient of the difference: where they share one, the comparison holds at every value
     * of the units, a negative constant included; otherwise it is mixed (`turn` says where). */
    compare(other: Poly): Order {
        const signs = new Set([...this.minus(other).terms.values()].map(Math.sign));
        if (!signs.size) return 'equal';
        if (signs.size > 1) return 'mixed';
        return signs.has(1) ? 'greater' : 'less';
    }

    /** Where a mixed comparison with `other` turns: a point only for one unit whose coefficients change sign once
     * (Descartes' rule bounds the turns by the sign changes); otherwise the difference, which says no more. */
    turn(other: Poly): string {
        const diff = this.minus(other);
        const keys = [...diff.terms.keys()].filter((key) => key !== '');
        const unit = units(keys[0] ?? '')[0];
        const degrees = [...diff.terms].map(([key, c]) => [units(key).length, c] as const).sort(([a], [b]) => a - b);
        const changes = degrees.filter(([, c], i) => i > 0 && Math.sign(c) !== Math.sign(degrees[i - 1]![1])).length;
        if (unit === undefined || changes !== 1 || keys.some((key) => units(key).some((u) => u !== unit))) {
            return `the difference ${diff} changes sign`;
        }
        const at = (x: number) => degrees.reduce((sum, [d, c]) => sum + c * x ** d, 0);
        const below = Math.sign(degrees[0]![1]);
        let [lo, hi] = [0, 1];
        while (Math.sign(at(hi)) === below) [lo, hi] = [hi, hi * 2];
        for (let i = 0; i < 100; i++) {
            const mid = (lo + hi) / 2;
            if (Math.sign(at(mid)) === below) lo = mid;
            else hi = mid;
        }
        return `the difference ${diff} turns at ${unit} = ${round(hi)}`;
    }

    /** A total order agreeing with `compare` wherever it decides: the order as the units grow, the difference's
     * term of highest degree deciding. */
    static order(a: Poly, b: Poly): number {
        const [first] = byDegree(a.minus(b).terms);
        return first ? Math.sign(first[1]) : 0;
    }

    /** Its terms, highest degree first, the constant last: `7 len(str) - 1`. */
    toString(): string {
        const terms = byDegree(this.terms);
        if (!terms.length) return '0';
        return terms
            .map(([key, c], i) => {
                const sign = c < 0 ? (i ? ' - ' : '-') : i ? ' + ' : '';
                const size = round(Math.abs(c));
                return sign + (key === '' ? size : size === '1' ? key : `${size} ${key}`);
            })
            .join('');
    }

    /** A number where it is constant; else each coefficient by its monomial, `1` the constant. */
    toJSON(): number | Record<string, number> {
        if (this.isConstant()) return this.constant;
        return Object.fromEntries(byDegree(this.terms).map(([key, c]) => [key === '' ? '1' : key, c]));
    }

    private normal(): Poly {
        return new Poly(new Map([...this.terms].filter(([, c]) => Math.abs(c) > EPSILON)));
    }
}

function units(key: string): string[] {
    return key === '' ? [] : key.split('·');
}

function byDegree(terms: ReadonlyMap<string, number>): [string, number][] {
    return [...terms].sort(([a], [b]) => units(b).length - units(a).length || (a < b ? -1 : a > b ? 1 : 0));
}

function round(value: number): string {
    return String(Math.round(value * 100) / 100);
}
