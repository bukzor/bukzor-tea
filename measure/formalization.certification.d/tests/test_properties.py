"""PROPERTY_CHECKS: MERGE_KEEPS, MOVE_KEEPS and SPLIT_WITHIN over the ways of
counting names, at `claims.md`'s premises (SHARE_NOTHING, CONCERN_WHOLE).

Merging, moving a component whole and splitting across a cut keep every
component whole, so its paths are unchanged and cancel: only names are scored
here. A component's signature is the names its parameters and its return
annotation name; by COMPONENT, a parameter or an output read by two components
would join them, so each signature name belongs to one component or to none
(an unread parameter's, "the rest").
"""

from collections.abc import Callable, Iterator
from dataclasses import dataclass
from enum import Enum, auto
from itertools import chain, combinations, product

type Names = frozenset[str]
NONE: Names = frozenset()


@dataclass(frozen=True)
class Component:
    names: Names  # what its body names
    signature: Names  # what its parameters' and return's annotations name


@dataclass(frozen=True)
class Part:
    components: tuple[Component, ...]
    rest: tuple[Names, ...] = ()  # each unread parameter's annotation

    @property
    def signature(self) -> Names:
        return NONE.union(*(c.signature for c in self.components), *self.rest)


class Counting(Enum):
    PER_PART = auto()  # each name once per part
    PER_COMPONENT = auto()  # PER_COMPONENT: the signature once, then per component
    BY_USE = auto()  # SIGNATURE_BY_USE: to the components using it, the rest once
    BY_USE_REST_EACH = auto()  # BY_USE, each unread parameter on its own


def names_paid(counting: Counting, part: Part) -> int:
    signature = part.signature
    match counting:
        case Counting.PER_PART:
            return len(signature.union(*(c.names for c in part.components)))
        case Counting.PER_COMPONENT:
            return len(signature) + sum(
                len(c.names - signature) for c in part.components
            )
        case Counting.BY_USE:
            used = sum(len(c.names | c.signature) for c in part.components)
            return used + len(NONE.union(*part.rest))
        case Counting.BY_USE_REST_EACH:
            used = sum(len(c.names | c.signature) for c in part.components)
            return used + sum(map(len, part.rest))


def score(counting: Counting, parts: list[Part]) -> int:
    return sum(names_paid(counting, part) for part in parts)


def merge(a: Part, b: Part) -> Part:
    return Part(a.components + b.components, a.rest + b.rest)


ALPHABET = "ab"
NAME_SETS: list[Names] = [
    frozenset(s)
    for s in chain.from_iterable(combinations(ALPHABET, n) for n in range(3))
]
COMPONENTS = [Component(n, s) for n, s in product(NAME_SETS, repeat=2)]


def parts(max_components: int) -> Iterator[Part]:
    for n in range(max_components + 1):
        for components in combinations(COMPONENTS, n):
            yield Part(components)
            for rest in NAME_SETS:
                yield Part(components, (rest,))


def merge_lowers(counting: Counting) -> bool:
    small = list(parts(1))
    return any(
        score(counting, [merge(a, b)]) < score(counting, [a, b])
        for a, b in product(small, repeat=2)
    )


def move_changes(counting: Counting) -> bool:
    """A component moved whole from one part to another, as its own component
    (CONCERN_WHOLE), its parameters with it."""
    small = list(parts(1))
    return any(
        score(counting, [Part((), a.rest), merge(Part((moved,)), b)])
        != score(counting, [a, b])
        for a, b in product(small, repeat=2)
        for moved in a.components
    )


def cut_split_lowers(counting: Counting, keep_rest: bool = True) -> bool:
    """A part of two components split into a part each, the rest with the
    first: across the cut no datum crosses."""
    return any(
        score(
            counting,
            [
                Part(p.components[:1], p.rest if keep_rest else ()),
                Part(p.components[1:]),
            ],
        )
        < score(counting, [p])
        for p in parts(2)
        if len(p.components) == 2
    )


PROPERTIES: dict[str, Callable[[Counting], bool]] = {
    "MERGE_KEEPS": merge_lowers,
    "MOVE_KEEPS": move_changes,
    "SPLIT_WITHIN": cut_split_lowers,
}


def property_grid() -> dict[Counting, set[str]]:
    """For each counting, the properties some small case breaks."""
    return {
        counting: {name for name, breaks in PROPERTIES.items() if breaks(counting)}
        for counting in Counting
    }


def test_split_within():
    """Across a cut, no counting gains: each part's signature is a subset of
    the whole's, and each component pays at least what it paid."""
    for counting in Counting:
        assert not cut_split_lowers(counting), counting


def test_split_within__control():
    """A split that loses an unread parameter lowers the score."""
    for counting in Counting:
        assert cut_split_lowers(counting, keep_rest=False), counting


def test_premise_hinges__merge_signature():
    """Two parts whose signatures both name `a`: merged, they pay `a` once."""
    a = Part((Component(NONE, frozenset("a")),))
    assert score(Counting.PER_COMPONENT, [merge(a, a)]) == 1
    assert score(Counting.PER_COMPONENT, [a, a]) == 2


def test_rest_each():
    """Two parts each with an unread parameter annotated `a`: BY_USE pays the
    rest once per part, so merged they pay `a` once; counted per parameter,
    twice."""
    a = Part((), (frozenset("a"),))
    assert score(Counting.BY_USE, [merge(a, a)]) < score(Counting.BY_USE, [a, a])
    assert score(Counting.BY_USE_REST_EACH, [merge(a, a)]) == 2


def test_property_checks():
    none: set[str] = set()
    assert property_grid() == {
        Counting.PER_PART: {"MERGE_KEEPS", "MOVE_KEEPS"},
        Counting.PER_COMPONENT: {"MERGE_KEEPS", "MOVE_KEEPS"},
        Counting.BY_USE: {"MERGE_KEEPS"},
        Counting.BY_USE_REST_EACH: none,
    }
