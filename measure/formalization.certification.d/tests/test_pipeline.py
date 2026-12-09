"""PIPELINE's claims, checked over every small case.

Each side of a regrouping is multilinear in the blocks' numbers, so agreement
on {0, 1} for every variable is agreement for all numbers (CHECKED).
"""

from collections.abc import Callable
from dataclasses import dataclass
from functools import reduce
from itertools import product
from math import isclose, log2, prod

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


def test_split_in_bits():
    """log2 carries sequence to a sum, so the parts sum to the whole and the
    composer adds its k names: a split never gains, at any sizes."""
    for k in range(2, 5):
        for factors in product(range(1, 7), repeat=k):
            assert isclose(split(LOG2, factors) - unsplit(LOG2, factors), k), factors


def test_split_in_bits__control():
    """In the naturals, SPLIT_ARITH's 3 x 4 gains."""
    factors = (3, 4)
    assert split(NATURALS, factors) < unsplit(NATURALS, factors) == prod(factors)
