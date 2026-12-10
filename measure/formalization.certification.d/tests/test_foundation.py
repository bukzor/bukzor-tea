"""FOUNDATION: a design as parts that state rules and use one another, scored
linearly in a vector of prices, and each move derived as a change in that score.

The score is linear in the prices, and so is every closed form below. Each
check runs over every price vector with entries in {1, 2}, which span the
space of price vectors, so an equality that holds here holds at all prices. A
claim of sign "at every price" is of a closed form whose terms all share that
sign.
"""

from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from enum import Enum, auto
from itertools import product
from math import prod


@dataclass(frozen=True)
class Prices:
    case: int  # one case told apart
    part: int  # one part, with its name: the fixed price of anything shared
    use: int  # one use of another part
    agreement: int  # one agreement between two copies of a rule, nowhere stated
    choice: int  # one choice a use makes among the cases of what it uses
    bundle: int  # one concern a part holds beyond its first
    told: int  # one fact a part tells its users
    traced: int  # one fact a part leaves a user to find out


NOTHING: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Concern:
    rules: frozenset[str] = frozenset()  # written out together, entangled
    uses: frozenset[str] = frozenset()  # the parts it uses


class Counting(Enum):
    """Who pays for a use."""

    PER_CONCERN = auto()  # each concern making it
    PER_PART = auto()  # each part, once however many of its concerns make it
    PER_PACKAGE = auto()  # the design, once


@dataclass(frozen=True)
class Part:
    concerns: frozenset[Concern] = frozenset()
    flags: int = 0  # two-way cases told apart, beyond its rules' own
    choices: int = 0  # choices made at its uses
    told: int = 0  # facts its users rely on, told
    untold: int = 0  # facts its users rely on, left to each to trace

    @property
    def states(self) -> frozenset[str]:
        return frozenset[str]().union(*(concern.rules for concern in self.concerns))

    @property
    def uses(self) -> frozenset[str]:
        return frozenset[str]().union(*(concern.uses for concern in self.concerns))


type Design = Mapping[str, Part]
type Sizes = Mapping[str, int]  # each rule's cases
type Bundling = Callable[[int], int]  # what holding so many concerns costs, in `bundle`

RULE = "rule"
CORE = "core"


def stating(*rules: str, uses: frozenset[str] = NOTHING) -> frozenset[Concern]:
    """Each rule a concern of its own, using `uses`."""
    return frozenset(Concern(frozenset({rule}), uses) for rule in rules)


def using(*names: str) -> frozenset[Concern]:
    """One concern that states nothing and uses `names`."""
    return frozenset({Concern(uses=frozenset(names))})


def rewritten(part: Part, rewrite: Callable[[Concern], Concern]) -> Part:
    """Each concern rewritten; one left stating and using nothing goes."""
    concerns = frozenset(rewrite(concern) for concern in part.concerns)
    return replace(part, concerns=concerns - {Concern()})


def unstated(part: Part, rule: str) -> Part:
    return rewritten(part, lambda c: replace(c, rules=c.rules - {rule}))


def renamed(part: Part, old: str, new: frozenset[str]) -> Part:
    """Each concern using `old` uses `new` in its place."""
    return rewritten(
        part, lambda c: replace(c, uses=c.uses - {old} | new) if old in c.uses else c
    )


def copies(design: Design, rule: str) -> int:
    return sum(rule in part.states for part in design.values())


def users(design: Design, name: str) -> frozenset[str]:
    return frozenset(user for user, part in design.items() if name in part.uses)


def per_extra(concerns: int) -> int:
    """Each concern beyond the first: the score's own bundling."""
    return max(concerns - 1, 0)


def part_score(
    prices: Prices,
    sizes: Sizes,
    part: Part,
    bundling: Bundling = per_extra,
    counting: Counting = Counting.PER_CONCERN,
) -> int:
    """Cases multiply within a concern and add across concerns; a concern
    that states nothing tells none apart."""
    cases = sum(
        prod(sizes[rule] for rule in concern.rules)
        for concern in part.concerns
        if concern.rules
    )
    match counting:
        case Counting.PER_CONCERN:
            uses = sum(len(concern.uses) for concern in part.concerns)
        case Counting.PER_PART:
            uses = len(part.uses)
        case Counting.PER_PACKAGE:
            uses = 0
    return (
        prices.part
        + prices.case * (cases + part.flags)
        + prices.bundle * bundling(len(part.concerns))
        + prices.use * uses
        + prices.choice * part.choices
        + prices.told * part.told
    )


def score(
    prices: Prices,
    sizes: Sizes,
    design: Design,
    bundling: Bundling = per_extra,
    counting: Counting = Counting.PER_CONCERN,
) -> int:
    """A function of the design alone: its parts summed; for each rule an
    agreement for every copy beyond the first; and each untold fact traced by
    every user of its part."""
    rules = frozenset[str]().union(*(part.states for part in design.values()))
    used = frozenset[str]().union(*(part.uses for part in design.values()))
    return (
        sum(
            part_score(prices, sizes, part, bundling, counting)
            for part in design.values()
        )
        + prices.use * (len(used) if counting is Counting.PER_PACKAGE else 0)
        + prices.agreement * sum(copies(design, rule) - 1 for rule in rules)
        + prices.traced
        * sum(part.untold * len(users(design, name)) for name, part in design.items())
    )


def localize(design: Design, rule: str) -> Design:
    """Every concern stating `rule` uses a new part of that name instead,
    which alone states it."""
    assert rule not in design, rule
    return {
        **{
            name: rewritten(
                part,
                lambda c: (
                    Concern(c.rules - {rule}, c.uses | {rule}) if rule in c.rules else c
                ),
            )
            for name, part in design.items()
        },
        rule: Part(concerns=stating(rule)),
    }


def inline(design: Design, name: str) -> Design:
    """`localize` undone: each concern using the part states its rules
    itself, and the part goes."""
    shared = design[name]
    assert not shared.uses and not shared.flags, shared
    return {
        user: rewritten(
            part,
            lambda c: (
                Concern(c.rules | shared.states, c.uses - {name})
                if name in c.uses
                else c
            ),
        )
        for user, part in design.items()
        if user != name
    }


def lower(design: Design, rule: str, into: str) -> Design:
    """The users of `into` that state `rule` stop, and `into` states it. Where
    some user did not state it, `into` tells the two kinds of user apart by a
    flag, and every user chooses."""
    above = users(design, into)
    flagged = any(rule not in design[user].states for user in above)

    def lowered(name: str, part: Part) -> Part:
        if name == into:
            return replace(
                part,
                concerns=part.concerns | stating(rule),
                flags=part.flags + flagged,
            )
        elif name in above:
            return replace(unstated(part, rule), choices=part.choices + flagged)
        else:
            return part

    return {name: lowered(name, part) for name, part in design.items()}


def drop(design: Design, name: str) -> Design:
    """A part that nothing uses goes."""
    assert not users(design, name), users(design, name)
    return {other: part for other, part in design.items() if other != name}


def merge(design: Design, kept: str, gone: str) -> Design:
    """Two parts become one, under the first's name."""
    a, b = design[kept], design[gone]
    assert not (a.uses | b.uses) & {kept, gone}, (a, b)
    merged = Part(
        a.concerns | b.concerns,
        a.flags + b.flags,
        a.choices + b.choices,
        a.told + b.told,
        a.untold + b.untold,
    )
    return {
        name: merged if name == kept else renamed(part, gone, frozenset({kept}))
        for name, part in design.items()
        if name != gone
    }


def cut(
    design: Design, name: str, concern: Concern, new: str, both: frozenset[str]
) -> Design:
    """`merge` undone: a concern leaves a part for a new part of its own, and
    the users in `both`, needing the two, use the two where they used the
    one."""
    assert new not in design, new
    assert both <= users(design, name), both
    part = design[name]
    return {
        **{
            user: (
                renamed(other, name, frozenset({name, new})) if user in both else other
            )
            for user, other in design.items()
        },
        name: replace(part, concerns=part.concerns - {concern}),
        new: Part(concerns=frozenset({concern})),
    }


def move(design: Design, concern: Concern, source: str, host: str) -> Design:
    a, b = design[source], design[host]
    return {
        **design,
        source: replace(a, concerns=a.concerns - {concern}),
        host: replace(b, concerns=b.concerns | {concern}),
    }


def split(design: Design, name: str) -> Design:
    """A part of one concern becomes a part for each of its rules, and itself
    states none and uses them."""
    part = design[name]
    (concern,) = part.concerns
    return {
        **design,
        name: replace(part, concerns=using(*concern.uses, *concern.rules)),
        **{rule: Part(concerns=stating(rule)) for rule in concern.rules},
    }


def tell(design: Design, name: str) -> Design:
    part = design[name]
    return {
        **design,
        name: replace(part, told=part.told + 1, untold=part.untold - 1),
    }


def restated(k: int) -> Design:
    """k users, each stating the rule."""
    return {f"user{i}": Part(concerns=stating(RULE)) for i in range(k)}


def layered(k: int, wanting: int) -> Design:
    """k users of one core, the first `wanting` of them stating the rule."""
    return {
        CORE: Part(),
        **{
            f"user{i}": Part(
                concerns=(
                    stating(RULE, uses=frozenset({CORE}))
                    if i < wanting
                    else using(CORE)
                )
            )
            for i in range(k)
        },
    }


def specials(k: int) -> Design:
    """k special rules, each stated in a part of its own with one user."""
    return {
        **{f"rule{i}": Part(concerns=stating(f"rule{i}")) for i in range(k)},
        **{f"user{i}": Part(concerns=using(f"rule{i}")) for i in range(k)},
    }


def generalized(k: int) -> Design:
    """One general rule in one part, each of the k users choosing its instance."""
    return {
        RULE: Part(concerns=stating(RULE)),
        **{f"user{i}": Part(concerns=using(RULE), choices=1) for i in range(k)},
    }


def pair(own_a: int, own_b: int, shared: int, uses: frozenset[str] = NOTHING) -> Design:
    """Parts a and b, each with concerns of its own and `shared` concerns the
    other states too, every concern using `uses`."""
    common = [f"s{i}" for i in range(shared)]
    return {
        "a": Part(stating(*(f"a{i}" for i in range(own_a)), *common, uses=uses)),
        "b": Part(stating(*(f"b{i}" for i in range(own_b)), *common, uses=uses)),
    }


def used(k: int, part: Part) -> Design:
    """`part`, as the core of k users."""
    return {
        CORE: part,
        **{f"user{i}": Part(concerns=using(CORE)) for i in range(k)},
    }


class AnySize(dict[str, int]):
    """Every rule the same size."""

    size: int

    def __init__(self, size: int):
        super().__init__()
        self.size = size

    def __missing__(self, rule: str) -> int:
        return self.size


PRICES = [Prices(*values) for values in product((1, 2), repeat=8)]
ONES = Prices(*[1] * 8)
SIZES = range(1, 4)
COUNTS = range(1, 5)


def grid() -> Iterator[tuple[Prices, int, int]]:
    """(prices, the rule's cases, how many users)."""
    return product(PRICES, SIZES, COUNTS)


def delta(prices: Prices, sizes: Sizes, before: Design, after: Design) -> int:
    return score(prices, sizes, after) - score(prices, sizes, before)


def localize_delta(prices: Prices, size: int, k: int) -> int:
    before = restated(k)
    return delta(prices, {RULE: size}, before, localize(before, RULE))


def waisted(k: int, needing_both: int) -> tuple[Design, Design]:
    """(whole, cut): a part of two concerns with k users, and the same with
    one concern cut out, `needing_both` of the users using the two."""
    whole = used(k, Part(concerns=stating("x", "y")))
    both = frozenset(f"user{i}" for i in range(needing_both))
    return whole, cut(whole, CORE, Concern(frozenset({"y"})), "new", both)


def test_inverse_moves():
    """Inlining what was localized gives back the design, as merging what was
    cut does, so by STATE each pair changes the score by opposite amounts."""
    for k in COUNTS:
        assert inline(localize(restated(k), RULE), RULE) == restated(k), k
        for needing_both in range(k + 1):
            whole, halves = waisted(k, needing_both)
            assert merge(halves, CORE, "new") == whole, (k, needing_both)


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
    sizes = {RULE: 2}
    assert score(ONES, sizes, restated(3)) == 11
    assert score(ONES, sizes, localize(restated(3), RULE)) == 9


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
        assert localize_delta(prices, size, 1) == prices.part + prices.use, prices


def lower_delta(prices: Prices, size: int, k: int, wanting: int) -> int:
    before = layered(k, wanting)
    return delta(prices, {RULE: size}, before, lower(before, RULE, CORE))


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
            found = lower_delta(prices, size, k, wanting)
            assert found == paid - saved, (prices, size, k, wanting)


def test_drop_needless():
    """A part nothing uses, dropped, lowers the score by all it cost."""
    for prices, size, k in grid():
        before = {**restated(k), "unused": Part(concerns=stating("unused"))}
        found = delta(prices, AnySize(size), before, drop(before, "unused"))
        assert found == -(prices.part + prices.case * size), (prices, size, k)


def test_drop_needed_restates():
    """A part its k users need, dropped, is restated in each: the score moves
    by the opposite of sharing it, so it falls only where sharing never paid."""
    for prices, size, k in grid():
        shared = localize(restated(k), RULE)
        found = delta(prices, {RULE: size}, shared, inline(shared, RULE))
        assert found == -localize_delta(prices, size, k), (prices, size, k)


def generalize_delta(prices: Prices, size: int, general: int, k: int) -> int:
    before = score(prices, AnySize(size), specials(k))
    return score(prices, {RULE: general}, generalized(k)) - before


def test_generalize_threshold():
    """k special rules become one general rule of `general` cases: the score
    falls where the k - 1 parts and the cases saved outweigh a choice in each
    user."""
    for prices, size, k in grid():
        for general in SIZES:
            saved = (k - 1) * prices.part + prices.case * (k * size - general)
            found = generalize_delta(prices, size, general, k)
            assert found == k * prices.choice - saved, (prices, size, general, k)


def test_fold_where_shared():
    """Two parts merged, `shared` of their concerns the same: a part saved,
    and for each shared concern a copy, its agreement and a bundling; against
    one bundling."""
    for prices, size, shared in product(PRICES, SIZES, range(3)):
        for own_a, own_b in product(range(3), repeat=2):
            if own_a + shared and own_b + shared:
                before = pair(own_a, own_b, shared)
                saved = prices.part + shared * (
                    prices.bundle + prices.case * size + prices.agreement
                )
                found = delta(prices, AnySize(size), before, merge(before, "a", "b"))
                assert found == prices.bundle - saved, (prices, own_a, own_b, shared)


def test_merge_bound():
    """Merging two parts that share nothing lowers the score exactly where a
    bundled concern costs less than a part."""
    for prices in PRICES:
        before = pair(1, 1, 0)
        lowers = delta(prices, AnySize(1), before, merge(before, "a", "b")) < 0
        assert lowers == (prices.bundle < prices.part), prices


def test_move_free():
    """A concern moved from a part that keeps another to a part that holds
    one changes nothing."""
    for prices, size in product(PRICES, SIZES):
        for own_a, own_b in product(range(2, 4), range(1, 4)):
            before = pair(own_a, own_b, 0)
            after = move(before, Concern(frozenset({"a0"})), "a", "b")
            assert delta(prices, AnySize(size), before, after) == 0, (own_a, own_b)


def tabled(values: Sequence[int]) -> Bundling:
    def bundling(concerns: int) -> int:
        return values[concerns]

    return bundling


def move_deltas(bundling: Bundling) -> Iterator[int]:
    """What each move between bundles changes: a concern from a part of 2 to
    5, which keeps another, to a part of 1 to 4."""
    for own_a, own_b in product(range(2, 6), range(1, 5)):
        before = pair(own_a, own_b, 0)
        after = move(before, Concern(frozenset({"a0"})), "a", "b")
        yield score(ONES, AnySize(1), after, bundling) - score(
            ONES, AnySize(1), before, bundling
        )


def test_fixed_price_keeps_moves():
    """Of every way to charge a part for the number of concerns it holds, up
    to five concerns at 0 to 2 each, the moves between bundles are all free
    exactly where the charge rises by one fixed step from the first concern
    on. Proof for every count: a move from a part of a to a part of b changes
    the score by (f(b + 1) - f(b)) - (f(a) - f(a - 1)), the step at b less the
    step at a - 1, and a - 1 and b each range over every count from 1. Such an
    f is f(1), a constant for each part, and a fixed price for each concern
    beyond the first."""
    for values in product(range(3), repeat=6):
        steps = {after - before for before, after in zip(values[1:], values[2:])}
        free = not any(move_deltas(tabled(values)))
        assert free == (len(steps) == 1), values


def test_fixed_price_keeps_moves__control():
    """A charge rising with each concern, the square of those beyond the
    first: one of three concerns moved to a part of one lowers the score by
    2 bundlings."""

    def convex(concerns: int) -> int:
        return per_extra(concerns) ** 2

    before = pair(3, 1, 0)
    after = move(before, Concern(frozenset({"a0"})), "a", "b")
    for prices in PRICES:
        found = score(prices, AnySize(1), after, convex) - score(
            prices, AnySize(1), before, convex
        )
        assert found == -2 * prices.bundle, prices


def test_emptying_move_is_merge():
    """A move that empties its source pays a bundling, and with the empty
    part dropped it is the merge."""
    for prices, own_b in product(PRICES, range(1, 4)):
        before = pair(1, own_b, 0)
        after = move(before, Concern(frozenset({"a0"})), "a", "b")
        assert delta(prices, AnySize(1), before, after) == prices.bundle, own_b
        assert drop(after, "a") == {"b": merge(before, "a", "b")["a"]}, own_b


def test_cut_at_waist():
    """A concern cut out of a part of two pays a part and a use for each user
    needing both, and saves a bundling."""
    for prices, size, k in grid():
        for needing_both in range(k + 1):
            whole, halves = waisted(k, needing_both)
            paid = prices.part + needing_both * prices.use
            found = delta(prices, AnySize(size), whole, halves)
            assert found == paid - prices.bundle, (prices, k, needing_both)


def test_split_inside():
    """A concern of entangled rules split into a part for each, the first
    part composing them: a part and a use for each rule, against the product
    of their cases less the sum."""
    shapes = (*product(range(1, 6), repeat=2), *product(range(1, 4), repeat=3))
    for prices, cases in product(PRICES, shapes):
        sizes = {f"r{i}": n for i, n in enumerate(cases)}
        before = {"whole": Part(frozenset({Concern(frozenset(sizes))}))}
        paid = len(cases) * (prices.part + prices.use)
        saved = prices.case * (prod(cases) - sum(cases))
        found = delta(prices, sizes, before, split(before, "whole"))
        assert found == paid - saved, (prices, cases)


def test_split_inside__listed():
    """3 x 4, every price 1: whole, 1 + 12 is 13; split, three parts, 3 + 4
    cases and two uses is 12."""
    sizes = {"x": 3, "y": 4}
    whole = {"whole": Part(frozenset({Concern(frozenset(sizes))}))}
    assert score(ONES, sizes, whole) == 13
    assert score(ONES, sizes, split(whole, "whole")) == 12


def tell_delta(prices: Prices, k: int) -> int:
    before = used(k, Part(untold=1))
    return delta(prices, {}, before, tell(before, CORE))


def test_tell_where_used():
    """A fact told costs its telling once, where untold it cost each of the
    k users a tracing."""
    for prices, k in product(PRICES, range(5)):
        assert tell_delta(prices, k) == prices.told - k * prices.traced, (prices, k)


def test_tell_where_used__control():
    """Where telling costs more than tracing, telling a part's one user
    raises the score: SHOWN is a premise on the prices."""
    for prices in PRICES:
        assert (tell_delta(prices, 1) > 0) == (prices.told > prices.traced), prices


def level_cost(scores: Sequence[int], equivalence: int, readers: int) -> int:
    """A level held in several representations shown equivalent: its keeper
    pays each and each showing, and a reader the least."""
    kept = sum(scores) + equivalence * (len(scores) - 1)
    return kept + readers * min(scores)


def test_representation_breaks_even():
    """A second representation costs itself and the showing, and saves each
    reader what it is simpler by, or nothing."""
    for first, second, equivalence in product(range(1, 6), repeat=3):
        for readers in range(5):
            alone = level_cost([first], equivalence, readers)
            assert alone == first * (1 + readers), (first, readers)
            added = level_cost([first, second], equivalence, readers)
            found = added - level_cost([first], equivalence, readers)
            saved = readers * max(first - second, 0)
            assert found == second + equivalence - saved, (first, second, readers)


LOG = frozenset({"log"})


def test_use_per_concern():
    """Two parts that share no rule, each using `log`: merged, they change
    the score by FOLD_WHERE_SHARED's bundle - part where a use is paid per
    concern or per package, and by a use less where it is paid per part. A
    concern using `log`, moved between bundles to a part that uses it already,
    is free but per part, where its source stops paying."""
    apart = pair(1, 1, 0, uses=LOG)
    merged = merge(apart, "a", "b")
    before = {**apart, "a": Part(stating("a0", uses=LOG) | stating("a1"))}
    after = move(before, Concern(frozenset({"a0"}), LOG), "a", "b")
    for prices, counting in product(PRICES, Counting):
        per_part = prices.use * (counting is Counting.PER_PART)

        def found(old: Design, new: Design) -> int:
            return score(prices, AnySize(1), new, counting=counting) - score(
                prices, AnySize(1), old, counting=counting
            )

        assert found(apart, merged) == prices.bundle - prices.part - per_part, counting
        assert found(before, after) == -per_part, counting


def test_use_per_concern__per_package():
    """Paid once per package, a use by a second user is free: sharing a rule
    pays one use whatever its users, and a cut pays one use where any user
    needs both halves, however many do."""
    for prices, size, k in grid():
        before = restated(k)
        shared = localize(before, RULE)
        saved = (k - 1) * (prices.case * size + prices.agreement)
        found = score(
            prices, {RULE: size}, shared, counting=Counting.PER_PACKAGE
        ) - score(prices, {RULE: size}, before, counting=Counting.PER_PACKAGE)
        assert found == prices.part + prices.use - saved, (prices, size, k)
        for needing_both in range(k + 1):
            whole, halves = waisted(k, needing_both)
            crossed = prices.use * (needing_both > 0)
            found = score(
                prices, AnySize(size), halves, counting=Counting.PER_PACKAGE
            ) - score(prices, AnySize(size), whole, counting=Counting.PER_PACKAGE)
            assert found == prices.part + crossed - prices.bundle, (k, needing_both)
