"""PIPELINE's claims, checked over every small case."""

from itertools import product

type Block = tuple[int, int]  # (paths that continue, paths that exit)


def then(first: Block, second: Block) -> Block:
    """A block followed by another: the continuing paths multiply, and the
    second block's exits are reached by each path that continued."""
    (c1, e1), (c2, e2) = first, second
    return (c1 * c2, e1 + c1 * e2)


def test_regroup():
    for a, b, c in product(product(range(4), repeat=2), repeat=3):
        assert then(then(a, b), c) == then(a, then(b, c)), (a, b, c)
