"""FOUNDATION: a design as parts that state rules and use one another, scored
linearly in a vector of prices, and the moves that share, place or drop a rule,
each derived as a change in that score.

Every check runs over every price vector with entries in 1..3, so a claim that
holds here holds whatever the prices' ratios within that range; the closed
forms are linear in the prices, so their signs are tested where they turn.
"""

from collections.abc import Iterator, Mapping
from dataclasses import dataclass, replace
from itertools import product


@dataclass(frozen=True)
class Prices:
    case: int  # one case told apart
    part: int  # one part, with its name: the fixed price of anything shared
    use: int  # one use of another part
    agreement: int  # one agreement between two copies of a rule, nowhere stated
    choice: int  # one choice a use makes among the cases of what it uses


@dataclass(frozen=True)
class Part:
    states: frozenset[str] = frozenset()  # the rules written out here
    uses: frozenset[str] = frozenset()  # the parts used
    flags: int = 0  # two-way cases told apart, beyond its rules' own
    choices: int = 0  # choices made at its uses


type Design = Mapping[str, Part]
type Sizes = Mapping[str, int]  # each rule's cases

RULE = "rule"
CORE = "core"
ONE_RULE = frozenset({RULE})


def copies(design: Design, rule: str) -> int:
    return sum(rule in part.states for part in design.values())


def part_score(prices: Prices, sizes: Sizes, part: Part) -> int:
    cases = sum(sizes[rule] for rule in part.states) + part.flags
    return (
        prices.part
        + prices.case * cases
        + prices.use * len(part.uses)
        + prices.choice * part.choices
    )


def score(prices: Prices, sizes: Sizes, design: Design) -> int:
    """A function of the design alone: its parts summed, and for each rule an
    agreement for every copy beyond the first."""
    rules = frozenset[str]().union(*(part.states for part in design.values()))
    return sum(
        part_score(prices, sizes, part) for part in design.values()
    ) + prices.agreement * sum(copies(design, rule) - 1 for rule in rules)


def users(design: Design, name: str) -> frozenset[str]:
    return frozenset(user for user, part in design.items() if name in part.uses)


def localize(design: Design, rule: str) -> Design:
    """Every part stating `rule` uses a new part of that name instead, which
    alone states it."""
    assert rule not in design, rule
    return {
        **{
            name: (
                replace(part, states=part.states - {rule}, uses=part.uses | {rule})
                if rule in part.states
                else part
            )
            for name, part in design.items()
        },
        rule: Part(states=frozenset({rule})),
    }


def inline(design: Design, name: str) -> Design:
    """`localize` undone: each user of the part states its rules itself, and
    the part goes."""
    shared = design[name]
    assert not shared.uses and not shared.flags, shared
    return {
        user: (
            replace(part, states=part.states | shared.states, uses=part.uses - {name})
            if name in part.uses
            else part
        )
        for user, part in design.items()
        if user != name
    }


def lower(design: Design, rule: str, into: str) -> Design:
    """The users of `into` that state `rule` stop, and `into` states it. Where
    some user did not state it, `into` tells the two kinds of user apart by a
    flag, and every user chooses."""
    using = users(design, into)
    flagged = any(rule not in design[user].states for user in using)

    def lowered(name: str, part: Part) -> Part:
        if name == into:
            return replace(
                part, states=part.states | {rule}, flags=part.flags + flagged
            )
        elif name in using:
            return replace(
                part, states=part.states - {rule}, choices=part.choices + flagged
            )
        else:
            return part

    return {name: lowered(name, part) for name, part in design.items()}


def drop(design: Design, name: str) -> Design:
    """A part that nothing uses goes."""
    assert not users(design, name), users(design, name)
    return {other: part for other, part in design.items() if other != name}


def restated(k: int) -> Design:
    """k users, each stating the rule."""
    return {f"user{i}": Part(states=ONE_RULE) for i in range(k)}


def layered(k: int, wanting: int) -> Design:
    """k users of one core, the first `wanting` of them stating the rule."""
    return {
        CORE: Part(),
        **{
            f"user{i}": Part(
                states=ONE_RULE if i < wanting else frozenset(),
                uses=frozenset({CORE}),
            )
            for i in range(k)
        },
    }


def specials(k: int) -> Design:
    """k special rules, each stated in a part of its own with one user."""
    return {
        **{f"rule{i}": Part(states=frozenset({f"rule{i}"})) for i in range(k)},
        **{f"user{i}": Part(uses=frozenset({f"rule{i}"})) for i in range(k)},
    }


def generalized(k: int) -> Design:
    """One general rule in one part, each of the k users choosing its instance."""
    return {
        RULE: Part(states=ONE_RULE),
        **{f"user{i}": Part(uses=ONE_RULE, choices=1) for i in range(k)},
    }


PRICES = [Prices(*values) for values in product(range(1, 4), repeat=5)]
SIZES = range(1, 4)
COUNTS = range(1, 5)


def grid() -> Iterator[tuple[Prices, int, int]]:
    """(prices, the rule's cases, how many users)."""
    return product(PRICES, SIZES, COUNTS)


def localize_delta(prices: Prices, size: int, k: int) -> int:
    before = restated(k)
    sizes = {RULE: size}
    return score(prices, sizes, localize(before, RULE)) - score(prices, sizes, before)


def test_inverse_moves():
    """Inlining what was localized gives back the design, so by STATE the two
    change the score by opposite amounts."""
    for k in COUNTS:
        assert inline(localize(restated(k), RULE), RULE) == restated(k), k


def test_break_even():
    """A rule in k users, shared: the score falls exactly where the k - 1
    copies saved, each with its agreement, outweigh the shared part and its k
    uses."""
    for prices, size, k in grid():
        saved = (k - 1) * (prices.case * size + prices.agreement)
        paid = prices.part + k * prices.use
        assert localize_delta(prices, size, k) == paid - saved, (prices, size, k)


def test_break_even__listed():
    """Three users of a two-case rule, every price 1: 3 x (1 + 2) + 2
    agreements is 11; shared, 3 x (1 + 1) + (1 + 2) is 9."""
    ones = Prices(1, 1, 1, 1, 1)
    sizes = {RULE: 2}
    assert score(ones, sizes, restated(3)) == 11
    assert score(ones, sizes, localize(restated(3), RULE)) == 9


def test_break_even__control():
    """With the agreement left out of the saving, the closed form calls some
    sharing a loss that the score calls a gain."""
    assert any(
        localize_delta(prices, size, k) < 0
        and (k - 1) * prices.case * size <= prices.part + k * prices.use
        for prices, size, k in grid()
    )


def test_one_use_loses():
    for prices, size, _ in grid():
        assert localize_delta(prices, size, 1) == prices.part + prices.use > 0, prices


def lower_delta(prices: Prices, size: int, k: int, wanting: int) -> int:
    before = layered(k, wanting)
    sizes = {RULE: size}
    return score(prices, sizes, lower(before, RULE, CORE)) - score(prices, sizes, before)


def test_lower_where_all_want():
    """Lowered into a layer that exists, a rule all k users stated saves k - 1
    copies and pays nothing; for one user it is a whole move, and keeps the
    score."""
    for prices, size, k in grid():
        saved = (k - 1) * (prices.case * size + prices.agreement)
        assert lower_delta(prices, size, k, k) == -saved, (prices, size, k)


def test_lower_flagged():
    """Where only some of the k users want the rule, lowering pays a case in
    the layer and a choice in every user, against the copies it saves among
    those who wanted it."""
    for prices, size, k in grid():
        for wanting in range(1, k):
            saved = (wanting - 1) * (prices.case * size + prices.agreement)
            paid = prices.case + k * prices.choice
            delta = lower_delta(prices, size, k, wanting)
            assert delta == paid - saved, (prices, size, k, wanting)


def test_lower_flagged__one_wants():
    """A rule one user wants, lowered into a layer several use, always costs."""
    for prices, size, k in grid():
        if k >= 2:
            assert lower_delta(prices, size, k, 1) > 0, (prices, size, k)


def test_drop_needless():
    """A part nothing uses, dropped, lowers the score by all it cost."""
    for prices, size, k in grid():
        sizes = {RULE: size, "unused": size}
        before = {**restated(k), "unused": Part(states=frozenset({"unused"}))}
        delta = score(prices, sizes, drop(before, "unused")) - score(
            prices, sizes, before
        )
        assert delta == -(prices.part + prices.case * size) < 0, (prices, size, k)


def test_drop_needed_restates():
    """A part its k users need, dropped, is restated in each: the score moves
    by the opposite of sharing it, so it falls only where sharing never paid."""
    for prices, size, k in grid():
        shared = localize(restated(k), RULE)
        sizes = {RULE: size}
        delta = score(prices, sizes, inline(shared, RULE)) - score(prices, sizes, shared)
        assert delta == -localize_delta(prices, size, k), (prices, size, k)


def generalize_delta(prices: Prices, size: int, general: int, k: int) -> int:
    before = score(prices, {f"rule{i}": size for i in range(k)}, specials(k))
    return score(prices, {RULE: general}, generalized(k)) - before


def test_generalize_threshold():
    """k special rules become one general rule of `general` cases: the score
    falls where the k - 1 parts and the cases saved outweigh a choice in each
    user."""
    for prices, size, k in grid():
        for general in SIZES:
            saved = (k - 1) * prices.part + prices.case * (k * size - general)
            delta = generalize_delta(prices, size, general, k)
            assert delta == k * prices.choice - saved, (prices, size, general, k)


def test_generalize_threshold__of_one():
    """One special rule made general, the general rule no smaller, always
    costs."""
    for prices, size, _ in grid():
        for general in range(size, 4):
            assert generalize_delta(prices, size, general, 1) > 0, (prices, size)
