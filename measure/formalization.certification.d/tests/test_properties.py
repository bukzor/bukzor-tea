"""PROPERTY_CHECKS: MERGE_NEVER_LOWERS, MOVE_KEEPS and SPLIT_GAINS_INSIDE over the ways of
counting names, at `simpler.md`'s premises (SHARING_IS_DATA, MOVE_BETWEEN_BUNDLES,
CONCERN_IS_COMPONENT).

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
from math import prod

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
    PER_PACKAGE = auto()  # each name once, wherever it is named


def names_paid(counting: Counting, part: Part) -> int:
    signature = part.signature
    match counting:
        case Counting.PER_PART | Counting.PER_PACKAGE:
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
    if counting is Counting.PER_PACKAGE:
        return len(NONE.union(*map(named, parts)))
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


def named(part: Part) -> Names:
    return part.signature.union(*(c.names for c in part.components))


def merge_lowers(counting: Counting, names_shared: bool = False) -> bool:
    """Where `names_shared`, a definition both parts name is shared, and such
    pairs are outside MERGE_NEVER_LOWERS (PREMISES' second reading)."""
    small = list(parts(1))
    return any(
        score(counting, [merge(a, b)]) < score(counting, [a, b])
        for a, b in product(small, repeat=2)
        if not (names_shared and named(a) & named(b))
    )


def moves(sources: int) -> Iterator[tuple[list[Part], list[Part]]]:
    """(before, after): a component moved whole from a part of up to
    `sources` components into a part of up to one."""
    for a, b in product(list(parts(sources)), list(parts(1))):
        for moved in a.components:
            left = tuple(c for c in a.components if c != moved)
            yield [a, b], [Part(left, a.rest), merge(Part((moved,)), b)]


def between_bundles(before: list[Part]) -> bool:
    """MOVE_BETWEEN_BUNDLES: from a part keeping another concern into one holding one."""
    return len(before[0].components) >= 2 and len(before[1].components) >= 1


def move_changes(counting: Counting) -> bool:
    """A component moved whole (MOVE_BETWEEN_BUNDLES), landing as a component of its
    own (CONCERN_IS_COMPONENT), its parameters with it."""
    return any(
        score(counting, after) != score(counting, before)
        for before, after in moves(2)
        if between_bundles(before)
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
    "MERGE_NEVER_LOWERS": merge_lowers,
    "MOVE_KEEPS": move_changes,
    "SPLIT_GAINS_INSIDE": cut_split_lowers,
}


def property_grid() -> dict[Counting, set[str]]:
    """For each counting, the properties some small case breaks."""
    return {
        counting: {name for name, breaks in PROPERTIES.items() if breaks(counting)}
        for counting in Counting
    }


def test_split_gains_inside():
    """Across a cut, no counting gains: each part's signature is a subset of
    the whole's, and each component pays at least what it paid."""
    for counting in Counting:
        assert not cut_split_lowers(counting), counting


def test_split_gains_inside__control():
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
        Counting.PER_PART: {"MERGE_NEVER_LOWERS", "MOVE_KEEPS"},
        Counting.PER_COMPONENT: {"MERGE_NEVER_LOWERS", "MOVE_KEEPS"},
        Counting.BY_USE: {"MERGE_NEVER_LOWERS"},
        Counting.BY_USE_REST_EACH: none,
        Counting.PER_PACKAGE: none,
    }


# DIRECT: a call graph, each part a body of paths and the parts it calls.
type Package = dict[str, tuple[int, frozenset[str]]]


def reached(package: Package, part: str) -> set[str]:
    seen: set[str] = set()
    todo = list(package[part][1])
    while todo:
        callee = todo.pop()
        if callee not in seen:
            seen.add(callee)
            todo.extend(package[callee][1])
    return seen


def call_score(transitive: bool, package: Package) -> int:
    """Each part pays its body and a name per callee; counted transitively, it
    also pays the body of every part it reaches."""
    return sum(
        body
        + len(callees)
        + (sum(package[q][0] for q in reached(package, p)) if transitive else 0)
        for p, (body, callees) in package.items()
    )


def callers(m: int, callee: str) -> Package:
    return {f"{callee}_caller{i}": (1, frozenset({callee})) for i in range(m)}


def split_package(factors: tuple[int, ...], m: int) -> tuple[Package, Package]:
    """(whole, split): a part of branches in sequence, called by m callers;
    split, a part per branch and a composer the callers call."""
    whole: Package = {"P": (prod(factors), frozenset()), **callers(m, "P")}
    parts = {f"P{i}": (f, frozenset[str]()) for i, f in enumerate(factors)}
    composer = {"C": (1, frozenset(parts))}
    return whole, {**parts, **composer, **callers(m, "C")}


def split_gains_at(transitive: bool, factors: tuple[int, ...], m: int) -> bool:
    whole, split = split_package(factors, m)
    return call_score(transitive, split) < call_score(transitive, whole)


def move_package(body: int, m_from: int, m_to: int) -> tuple[Package, Package]:
    """(before, after): a concern of `body` paths moved whole from A, with
    m_from callers, to B, with m_to; each keeps one path of its own."""
    before: Package = {
        "A": (1 + body, frozenset()),
        "B": (1, frozenset()),
        **callers(m_from, "A"),
        **callers(m_to, "B"),
    }
    return before, {**before, "A": (1, frozenset()), "B": (1 + body, frozenset())}


def test_direct_by_move():
    """Counted transitively, a move charges the concern's body to the callers
    of the part it lands in: moving 1 path from a part with no caller to one
    with a caller raises the score by 1. Counted directly, no move changes it."""
    before, after = move_package(1, 0, 1)
    assert call_score(True, after) - call_score(True, before) == 1
    for body, m_from, m_to in product(range(1, 4), range(3), range(3)):
        before, after = move_package(body, m_from, m_to)
        assert call_score(False, after) == call_score(False, before)


def test_direct_by_move__split():
    """Counted transitively, a split still gains past a threshold that moves
    with the callers: 3 x 4 loses with no caller and gains with 2; 5 x 5 gains
    with none. Counted directly, the threshold is SPLIT_ARITH's."""
    assert not split_gains_at(True, (3, 4), 0)
    assert split_gains_at(True, (3, 4), 2)
    assert split_gains_at(True, (5, 5), 0)
    for m in range(3):
        for factors in product(range(1, 7), repeat=2):
            gains = split_gains_at(False, factors, m)
            assert gains == (prod(factors) > sum(factors) + 3), (factors, m)


def test_premise_hinges__names_shared():
    """Where a definition named in common is shared, every counting meets
    MERGE_NEVER_LOWERS, and PER_COMPONENT is no longer derived."""
    for counting in Counting:
        assert not merge_lowers(counting, names_shared=True), counting


# SHARED_COUNTS, for SHARED_NAME: a split inside a component, its halves naming N1 and N2 and
# reading parameters annotated A1 and A2 of the whole's A, outside types.
def split_names_delta(
    counting: Counting,
    halves: tuple[Names, Names],
    annotations: tuple[Names, Names, Names],
    types_to_widths: bool,
) -> int:
    """The names a split adds to SPLIT_ARITH's count: each half a part, and a
    composer reading the whole's parameters."""
    (n1, n2), (a1, a2, a) = halves, annotations
    if types_to_widths:
        a1 = a2 = a = NONE
    whole = [Part((Component(n1 | n2, a),))]
    split = [
        Part((Component(n1, a1),)),
        Part((Component(n2, a2),)),
        Part((Component(NONE, a),)),
    ]
    return score(counting, split) - score(counting, whole)


def shared_name_cases() -> Iterator[tuple[tuple[Names, Names], tuple[Names, ...]]]:
    operations = [frozenset(s) for s in ("", "x", "y", "xy")]
    types = [frozenset(s) for s in ("", "s", "t", "st")]
    for n1, n2 in product(operations, repeat=2):
        for a in types:
            subsets = [t for t in types if t <= a]
            for a1, a2 in product(subsets, repeat=2):
                yield (n1, n2), (a1, a2, a)


def test_shared_counts():
    """Per package, a split adds no names, and SPLIT_ARITH's threshold stands.
    Per component, it adds the operations both halves name, and the outside
    types each half's signature repeats unless WIDTHS prices them."""
    for halves, (a1, a2, a) in shared_name_cases():
        shared = len(halves[0] & halves[1])
        for to_widths in (False, True):
            args = (halves, (a1, a2, a), to_widths)
            assert split_names_delta(Counting.PER_PACKAGE, *args) == 0
            repeats = 0 if to_widths else len(a1) + len(a2)
            assert split_names_delta(Counting.BY_USE_REST_EACH, *args) == (
                shared + repeats
            )


def test_shared_counts__lookups():
    """3 x 4, both halves reading parameters of three outside types: 16 against
    12 when types are names; left to WIDTHS, SPLIT_ARITH's 10 against 12."""
    halves = (NONE, NONE)
    types = frozenset("fls")  # float, Literal, str
    annotations = (types, types, types)
    for to_widths, total in ((False, 16), (True, 10)):
        delta = split_names_delta(
            Counting.BY_USE_REST_EACH, halves, annotations, to_widths
        )
        assert 3 + 4 + 1 + 2 + delta == total


def test_shared_counts__restated():
    """A rule restated in r readers (`str.strip` in each): per package it costs
    1 whatever r, so a restatement costs nothing (RESTATED_COSTS fails); per
    component, r."""
    for r in range(1, 5):
        readers = [Part((Component(frozenset({"strip"}), NONE),)) for _ in range(r)]
        assert score(Counting.PER_PACKAGE, readers) == 1
        assert score(Counting.BY_USE_REST_EACH, readers) == r


# FIXED_PRICE_KEEPS_MOVES, for FIXED_BUNDLE_PRICE: a price per part by how many concerns
# (components) it bundles, added to a counting that keeps the properties.
type Price = Callable[[int], int]


def per_extra(concerns: int) -> int:
    """FIXED_BUNDLE_PRICE's charge: a fixed price for each concern beyond the first."""
    return max(concerns - 1, 0)


def convex(concerns: int) -> int:
    """A control: each extra concern costs more than the last."""
    return per_extra(concerns) ** 2


def bundled(price: Price, parts: list[Part]) -> int:
    return score(Counting.BY_USE_REST_EACH, parts) + sum(
        price(len(p.components)) for p in parts
    )


def move_delta(price: Price, c_from: int, c_to: int) -> int:
    before = price(c_from) + price(c_to)
    return price(c_from - 1) + price(c_to + 1) - before


def test_fixed_price_keeps_moves():
    """Per extra concern, a move changes the score by [the host had a concern]
    - [the source keeps one]: 0 between bundles, +1 where it empties its source
    into a host (a merge), -1 where it fills an empty host (a split). Proof for
    every count: per_extra(c + 1) - per_extra(c) is 1 for c >= 1 and 0 at 0.
    Any price keeping moves between bundles has a constant step from 1 on, so
    is per_extra times a price, plus a constant per part."""
    for c_from, c_to in product(range(1, 6), range(6)):
        expected = (c_to >= 1) - (c_from >= 2)
        assert move_delta(per_extra, c_from, c_to) == expected, (c_from, c_to)
    for before, after in moves(2):
        if between_bundles(before):
            assert bundled(per_extra, after) == bundled(per_extra, before)


def test_fixed_price_keeps_moves__control():
    """A rising price breaks a move between bundles."""
    assert move_delta(convex, 3, 1) == -2
    x, y, z, w = (Component(frozenset(n), NONE) for n in "xyzw")
    before = [Part((x, y)), Part((z, w))]
    after = [Part((y,)), Part((x, z, w))]
    assert bundled(convex, after) - bundled(convex, before) == 2


def test_fixed_price_keeps_moves__merge():
    """Merging two parts with a concern each raises the score by exactly the
    price; a cut between two concerns lowers it by exactly the price."""
    for a, b in product(list(parts(1)), repeat=2):
        if a.components and b.components:
            raised = bundled(per_extra, [merge(a, b)]) - bundled(per_extra, [a, b])
            assert raised == 1
    for p in parts(2):
        if len(p.components) == 2:
            halves = [Part(p.components[:1], p.rest), Part(p.components[1:])]
            assert bundled(per_extra, halves) - bundled(per_extra, [p]) == -1


def test_fixed_price_keeps_moves__inside():
    """A split inside a concern leaves every part one concern, so the price
    leaves SPLIT_ARITH's threshold where it was."""
    for halves, annotations in shared_name_cases():
        whole = [Part((Component(halves[0] | halves[1], annotations[2]),))]
        split = [
            Part((Component(halves[0], annotations[0]),)),
            Part((Component(halves[1], annotations[1]),)),
            Part((Component(NONE, annotations[2]),)),
        ]
        assert bundled(per_extra, split) - bundled(per_extra, whole) == (
            score(Counting.BY_USE_REST_EACH, split)
            - score(Counting.BY_USE_REST_EACH, whole)
        )


def test_emptying_move_is_merge():
    """A move that empties a part of one concern and no unread parameter
    leaves exactly the merge, so no measure keeps that move and raises the
    merge: MOVE_KEEPS and BUNDLING_COSTS conflict there, whatever the price."""
    for (a, b), after in moves(1):
        if not a.rest:
            assert after[0] == Part(())
            assert after[1].components == merge(a, b).components
            assert after[1].rest == merge(a, b).rest
