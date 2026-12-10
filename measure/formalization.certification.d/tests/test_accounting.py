"""ACCOUNTING's claims, over every small parameter and ACCOUNT_GRID's six
settings: whether a rejected value is a class, by the reference a choice is
measured against."""

from collections.abc import Callable, Iterator
from dataclasses import dataclass
from enum import Enum, auto
from itertools import product
from math import isclose, log2

TOLERANCE = 1e-9


@dataclass(frozen=True)
class Parameter:
    declared: int  # how many values its type admits
    classes: tuple[int, ...]  # the sizes of the accepted classes told apart

    @property
    def accepted(self) -> int:
        return sum(self.classes)

    @property
    def shares(self) -> list[float]:
        return [size / self.accepted for size in self.classes]


def partitions(n: int, largest: int | None = None) -> Iterator[tuple[int, ...]]:
    largest = n if largest is None else largest
    if n == 0:
        yield ()
    for first in range(min(n, largest), 0, -1):
        for rest in partitions(n - first, first):
            yield (first, *rest)


def parameters(bound: int = 7) -> Iterator[Parameter]:
    for declared in range(1, bound + 1):
        for accepted in range(1, declared + 1):
            for classes in partitions(accepted):
                yield Parameter(declared, classes)


def rejected_as_class(p: Parameter) -> Parameter:
    rejected = p.declared - p.accepted
    return Parameter(p.declared, p.classes + ((rejected,) if rejected else ()))


def entropy(distribution: list[float]) -> float:
    return -sum(q * log2(q) for q in distribution if q)


def contract(p: Parameter) -> float:
    return log2(p.declared / p.accepted)


def by_count(p: Parameter) -> tuple[float, float, float]:
    """(contract, choice, residue), for k classes: DECOMPOSE's count."""
    k = len(p.classes)
    return (contract(p), log2(k), log2(p.accepted / k))


def by_share(p: Parameter) -> tuple[float, float, float]:
    """(contract, choice, residue), for an argument uniform over the accepted
    values: the chain rule."""
    residue = sum(q * log2(size) for q, size in zip(p.shares, p.classes))
    return (contract(p), entropy(p.shares), residue)


class Reference(Enum):
    SHARES = auto()  # the classes' shares of the accepted values
    UNIFORM = auto()  # uniform over the classes, measured over values
    CLASSES = auto()  # CLASS_LEVEL: measured over the classes


def literal(reference: Reference, p: Parameter, c: int) -> float:
    """What an argument known to lie in class c pays."""
    k = len(p.classes)
    match reference:
        case Reference.SHARES:
            return -log2(p.shares[c])
        case Reference.UNIFORM:
            return log2(k)
        case Reference.CLASSES:
            return log2(k / 1)


def pass_through(reference: Reference, p: Parameter) -> float:
    """What a caller passing on its own input of the declared type pays."""
    k = len(p.classes)
    match reference:
        case Reference.SHARES:
            return 0.0  # the shares against themselves
        case Reference.UNIFORM:
            return sum(q * log2(q * k) for q in p.shares)  # shares against 1/k
        case Reference.CLASSES:
            return log2(k / k)


def literal_bounded(reference: Reference, p: Parameter) -> bool:
    bound = log2(len(p.classes)) + TOLERANCE
    return all(literal(reference, p, c) <= bound for c in range(len(p.classes)))


def pass_free(reference: Reference, p: Parameter) -> bool:
    return isclose(pass_through(reference, p), 0, abs_tol=TOLERANCE)


def sums_to_declared(p: Parameter) -> bool:
    whole = log2(p.declared)
    return all(isclose(sum(terms), whole) for terms in (by_count(p), by_share(p)))


type Desideratum = Callable[[Reference, Parameter, Parameter], bool]

DESIDERATA: dict[str, Desideratum] = {
    "LITERAL_BOUNDED": lambda ref, _, p: literal_bounded(ref, p),
    "CALLS_LIMITED": lambda ref, _, p: pass_free(ref, p),
    "STRINGLY": lambda _, given, p: given.declared == given.accepted or contract(p) > 0,
    "DECOMPOSE": lambda _, __, p: sums_to_declared(p),
}


def account_grid() -> dict[tuple[bool, Reference], set[str]]:
    """For each setting, the desiderata some small parameter fails."""
    grid: dict[tuple[bool, Reference], set[str]] = {}
    for error_class, reference in product((False, True), Reference):
        grid[error_class, reference] = {
            name
            for name, holds in DESIDERATA.items()
            for given in parameters()
            if not holds(
                reference,
                given,
                rejected_as_class(given) if error_class else given,
            )
        }
    return grid


def test_decompose():
    for p in parameters():
        assert sums_to_declared(p), p


def test_stringly_split():
    """A 7-bit `mode` split three ways, one value each: the residue is 0."""
    contract_, choice, residue = by_count(Parameter(2**7, (1, 1, 1)))
    assert isclose(contract_, 7 - log2(3)) and isclose(choice, log2(3))
    assert residue == 0


def test_ref_conflict():
    """Measured over values, a reference meets both desiderata exactly where
    the classes are equal in size."""
    for reference in (Reference.SHARES, Reference.UNIFORM):
        for p in parameters():
            both = literal_bounded(reference, p) and pass_free(reference, p)
            assert both == (len(set(p.classes)) == 1), (reference, p)


def test_class_level():
    for p in parameters():
        assert literal_bounded(Reference.CLASSES, p), p
        assert pass_free(Reference.CLASSES, p), p


def test_error_bits_to_residue():
    """A rejected value as a class: the contract is 0, and the choice and the
    residue carry the declared width between them."""
    for given in parameters():
        p = rejected_as_class(given)
        assert contract(p) == 0, given
        assert sums_to_declared(p), given


def test_error_bits_to_residue__stringly():
    """STRINGLY's 7-bit `mode` split three ways: as a class, its 125 rejected
    values take the contract's bits into the residue, which nobody pays."""
    given = Parameter(2**7, (1, 1, 1))
    before, after = by_count(given), by_count(rejected_as_class(given))
    assert isclose(after[1] - before[1], log2(4 / 3))
    assert (before[2], after[2]) == (0, 5)


def test_account_grid():
    """Where each setting fails is the result; the failures are the controls."""
    none: set[str] = set()
    assert account_grid() == {
        (False, Reference.SHARES): {"LITERAL_BOUNDED"},
        (False, Reference.UNIFORM): {"CALLS_LIMITED"},
        (False, Reference.CLASSES): none,
        (True, Reference.SHARES): {"LITERAL_BOUNDED", "STRINGLY"},
        (True, Reference.UNIFORM): {"CALLS_LIMITED", "STRINGLY"},
        (True, Reference.CLASSES): {"STRINGLY"},
    }
