"""PIPELINE's claims, checked over every small case.

Each side of a regrouping is multilinear in the blocks' numbers, so agreement
on {0, 1} for every variable is agreement for all numbers (CHECKED).
"""

from collections.abc import Callable
from dataclasses import dataclass
from functools import reduce
from itertools import product
from math import isclose, log2, prod

TOLERANCE = 1e-9

type Block = tuple[int, int]  # (paths that continue, paths that exit)
# (continue, their writes, exit, their writes)
type Weighted = tuple[int, int, int, int]
# for one attribute: (continue, of them assigning it, exit, of them assigning it)
type Attributed = tuple[int, int, int, int]
type Path = tuple[frozenset[str], bool]  # (attributes assigned, exits)


def then(first: Block, second: Block) -> Block:
    """A block followed by another: the continuing paths multiply, and the
    second block's exits are reached by each path that continued."""
    (c1, e1), (c2, e2) = first, second
    return (c1 * c2, e1 + c1 * e2)


def then_runs_on(first: Block, second: Block) -> Block:
    """The control: a path that exited runs on into the second block."""
    (c1, e1), (c2, e2) = first, second
    return (c1 * c2, e1 + (c1 + e1) * e2)


def then_weighted(first: Weighted, second: Weighted) -> Weighted:
    """`then`, each path weighed by the writes along it, summed over paths."""
    (c1, w1, e1, x1), (c2, w2, e2, x2) = first, second
    return (c1 * c2, w1 * c2 + c1 * w2, e1 + c1 * e2, x1 + w1 * e2 + c1 * x2)


def then_attribute(first: Attributed, second: Attributed) -> Attributed:
    """`then`, for one attribute: a path through both halves assigns it where
    either half does, so the pairs assigning it are all pairs but those where
    neither does."""
    (c1, v1, e1, u1), (c2, v2, e2, u2) = first, second
    return (
        c1 * c2,
        c1 * v2 + v1 * c2 - v1 * v2,
        e1 + c1 * e2,
        u1 + c1 * u2 + v1 * e2 - v1 * u2,
    )


def associative[T](op: Callable[[T, T], T], values: list[T]) -> bool:
    return all(
        op(op(a, b), c) == op(a, op(b, c)) for a, b, c in product(values, repeat=3)
    )


BITS: list[Block] = [(c, e) for c, e in product(range(2), repeat=2)]
FOUR_BITS: list[tuple[int, int, int, int]] = [
    (a, b, c, d) for a, b, c, d in product(range(2), repeat=4)
]


def test_regroup():
    assert associative(then, BITS)


def test_regroup__control():
    assert not associative(then_runs_on, BITS)


def test_weighted_block():
    assert associative(then_weighted, FOUR_BITS)


def test_weighted_block__sums_paths():
    """The summary agrees with listing the paths: two arms, then two arms."""
    first = [(1, False), (2, False), (0, True)]  # (writes, exits) per path
    second = [(0, False), (3, True)]
    paths = [(w, x) for w, x in first if x] + [
        (w1 + w2, x2) for w1, x1 in first if not x1 for w2, x2 in second
    ]

    def summary(ps: list[tuple[int, bool]]) -> Weighted:
        go = [w for w, x in ps if not x]
        out = [w for w, x in ps if x]
        return (len(go), sum(go), len(out), sum(out))

    assert then_weighted(summary(first), summary(second)) == summary(paths)


def test_writes_counted():
    assert associative(then_attribute, FOUR_BITS)


def test_writes_counted__lists_paths():
    """The summary agrees with listing the paths, `x` assigned in both halves
    counted once: two arms, then two arms."""
    first: list[Path] = [(frozenset("x"), False), (frozenset(), False)]
    first += [(frozenset("y"), True)]
    second: list[Path] = [(frozenset("xy"), False), (frozenset("x"), True)]
    paths = [p for p in first if p[1]] + [
        (a1 | a2, x2) for a1, x1 in first if not x1 for a2, x2 in second
    ]

    def summary(ps: list[Path], attribute: str) -> Attributed:
        go = [a for a, x in ps if not x]
        out = [a for a, x in ps if x]
        return (
            len(go),
            sum(attribute in a for a in go),
            len(out),
            sum(attribute in a for a in out),
        )

    for attribute in "xy":
        assert then_attribute(
            summary(first, attribute), summary(second, attribute)
        ) == summary(paths, attribute), attribute


@dataclass(frozen=True)
class Algebra:
    lift: Callable[[int], float]  # a count of paths, in the algebra
    times: Callable[[float, float], float]  # sequence


NATURALS = Algebra(lift=float, times=lambda a, b: a * b)
LOG2 = Algebra(lift=log2, times=lambda a, b: a + b)


def unsplit(algebra: Algebra, factors: tuple[int, ...]) -> float:
    """One component: branches in sequence that all continue."""
    return reduce(algebra.times, map(algebra.lift, factors))


def split(algebra: Algebra, factors: tuple[int, ...]) -> float:
    """A part per branch, and a composer of one path naming each part."""
    return sum(map(algebra.lift, factors)) + algebra.lift(1) + len(factors)


def test_bits_never_split():
    """log2 carries sequence to a sum, so the parts sum to the whole and the
    composer adds its k names: a split never gains, at any sizes."""
    for k in range(2, 5):
        for factors in product(range(1, 7), repeat=k):
            assert isclose(split(LOG2, factors) - unsplit(LOG2, factors), k), factors


def test_bits_never_split__control():
    """In the naturals, SPLIT_ARITH's 3 x 4 gains."""
    factors = (3, 4)
    assert split(NATURALS, factors) < unsplit(NATURALS, factors) == prod(factors)


def split_gains_by_rule(sizes: tuple[int, ...]) -> bool:
    """SPLIT_ARITH as `claims.md` states it."""
    return prod(sizes) > sum(sizes) + len(sizes) + 1


def split_paths(blocks: tuple[Block, ...]) -> tuple[int, int]:
    """(whole, split): a part per block, each paying its own paths; a composer
    calling them in turn, returning after each but the last that may exit."""
    composer = 1 + sum(1 for _, e in blocks[:-1] if e) + len(blocks)
    return sum(reduce(then, blocks)), sum(c + e for c, e in blocks) + composer


def split_gains(blocks: tuple[Block, ...]) -> bool:
    whole, parts = split_paths(blocks)
    return parts < whole


def test_split_exits():
    """The rule is exact where every block but the last continues."""
    for k in (2, 3):
        for factors in product(range(1, 7), repeat=k):
            blocks = tuple((f, 0) for f in factors)
            assert split_gains(blocks) == split_gains_by_rule(factors), factors


def test_split_exits__early_return():
    """3 x 4 whose first branch returns early on 2 of its 3 cases: the rule
    sees 12 against 10, a gain; the paths are 4 + 2 = 6 against 11."""
    blocks: tuple[Block, ...] = ((1, 2), (4, 0))
    assert split_gains_by_rule((3, 4))
    assert split_paths(blocks) == (6, 11)


def split_writes(first: Attributed, second: Attributed) -> tuple[int, int]:
    """(whole, split) for two continuing blocks and one attribute: each path
    weighs 1 + the attribute if it assigns it; the composer writes nothing."""
    c, v, _, _ = then_attribute(first, second)
    (c1, v1, _, _), (c2, v2, _, _) = first, second
    return c + v, (c1 + v1) + (c2 + v2) + 1 + 2


def test_split_writes():
    """Writes multiply with paths in the whole, so a split gains sooner: 2 x 3
    whose second branch assigns `self.x` on all 3 arms gains, 12 against 11,
    where SPLIT_ARITH's 6 against 8 does not."""
    assert split_writes((2, 0, 0, 0), (3, 3, 0, 0)) == (12, 11)
    assert not split_gains_by_rule((2, 3))


def test_split_writes__never_loses():
    """Up to 7 arms a branch, no split that gains without writes loses with
    them."""
    for c1, c2 in product(range(1, 8), repeat=2):
        if not split_gains_by_rule((c1, c2)):
            continue
        for v1, v2 in product(range(c1 + 1), range(c2 + 1)):
            whole, parts = split_writes((c1, v1, 0, 0), (c2, v2, 0, 0))
            assert parts < whole, (c1, v1, c2, v2)


def union_width(a: float, b: float) -> float:
    return log2(2**a + 2**b)


def test_union_error():
    """Priced as a sum, a union of widths a and b errs by at most the narrower
    above, and at most 1 bit below: log2(2^a + 2^b) lies within
    [max, max + 1]."""
    widths = [0, 0.25, 0.5, 1, 2, 7, 21]
    for a, b in product(widths, repeat=2):
        error = a + b - union_width(a, b)
        assert -1 - TOLERANCE <= error <= min(a, b) + TOLERANCE, (a, b)


def test_union_error__none():
    """`str | None` (7 `len(str)` and 0): the sum underestimates, by 1 bit at
    `len(str)` = 0 and under 0.012 from 1."""
    assert isclose(7 * 0 + 0 - union_width(7 * 0, 0), -1)
    assert -0.012 < 7 * 1 + 0 - union_width(7 * 1, 0) < 0


def test_poly_turns():
    """(len(str) - 1)^2 has mixed signs and never turns: Descartes' rule
    bounds the positive turning points by the sign changes, here 2, and a
    single point exists only at one."""
    coefficients = (1, -2, 1)  # highest power first
    assert sorted({c > 0 for c in coefficients}) == [False, True]
    for tenth in range(101):
        length = tenth / 10
        assert sum(c * length ** (2 - i) for i, c in enumerate(coefficients)) >= 0
