"""COST_OF_CHANGE: the clean room's cost model (`clean-room/design.md`), and
the results `goals.md` asks be made precise that follow from its
definitions alone. A variant V pays, for a change δ and n callers,
cost_V(δ, n) = re_V(δ) + n · leak_V(δ), where re = read + edit. A
weighting w ≥ 0 over the changes totals it.
"""

import z3

DELTAS = range(1, 5)  # every number of changes up to this bound

type Terms = list[z3.ArithRef]


def reals(name: str, k: int) -> Terms:
    return [z3.Real(f"{name}{i}") for i in range(k)]


def proved(given: list[z3.BoolRef], *counter: z3.BoolRef) -> bool:
    """The givens leave no case where the counter-claim holds."""
    solver = z3.Solver()
    solver.add(*given, *counter)
    return solver.check() == z3.unsat


def total(re: Terms, leak: Terms, w: Terms, n: z3.ArithRef) -> z3.ArithRef:
    found: z3.ArithRef = z3.RealVal(0)
    for wi, r, l in zip(w, re, leak):
        found = found + wi * (r + n * l)
    return found


def model(k: int) -> tuple[Terms, Terms, Terms, Terms, list[z3.BoolRef]]:
    re_a, leak_a, re_b, leak_b = (reals(x, k) for x in ("ra", "la", "rb", "lb"))
    nonneg = [x >= 0 for x in re_a + leak_a + re_b + leak_b]
    return re_a, leak_a, re_b, leak_b, nonneg


def test_callers_drop_out():
    """Where A dominates B, A costs no more for every weighting over the
    changes and every number of callers: neither has any bearing."""
    for k in DELTAS:
        re_a, leak_a, re_b, leak_b, nonneg = model(k)
        w, n = reals("w", k), z3.Real("n")
        dominates = [ra <= rb for ra, rb in zip(re_a, re_b)] + [
            la <= lb for la, lb in zip(leak_a, leak_b)
        ]
        given = nonneg + dominates + [n >= 0] + [x >= 0 for x in w]
        assert proved(given, total(re_a, leak_a, w, n) > total(re_b, leak_b, w, n))


def test_callers_drop_out__only_there():
    """And only there: where A is worse on some change in either term, some
    weighting and some number of callers make A cost more. So the ranking
    is the same for every weighting and every n exactly where one side
    dominates the other; everywhere else it turns on a weight."""
    zero, one = z3.RealVal(0), z3.RealVal(1)
    for k in DELTAS:
        re_a, leak_a, re_b, leak_b, nonneg = model(k)
        for i in range(k):
            w: Terms = [one if j == i else zero for j in range(k)]
            # worse to read and edit: all weight on that change, no callers
            assert proved(
                nonneg + [re_a[i] > re_b[i]],
                total(re_a, leak_a, w, zero) <= total(re_b, leak_b, w, zero),
            )
            # worse in leak: all weight on that change, callers past n*
            star = z3.Real("star")  # n* · Δleak = Δre
            crossing = star * (leak_a[i] - leak_b[i]) == re_b[i] - re_a[i]
            for case, n in ((star > 0, star + 1), (star <= 0, one)):
                assert proved(
                    nonneg + [leak_a[i] > leak_b[i], crossing, case],
                    total(re_a, leak_a, w, n) <= total(re_b, leak_b, w, n),
                )


def test_crossover():
    """Where one change trades the terms, A cheaper to read and edit and B
    cheaper in leak, A costs less below n* = Δre / Δleak callers, the same
    at n*, and more above it."""
    ra, la, rb, lb, n, star = (
        z3.Real(x) for x in ("ra", "la", "rb", "lb", "n", "star")
    )
    given = [ra >= 0, rb >= 0, la >= 0, lb >= 0, n >= 0, ra < rb, la > lb]
    given.append(star * (la - lb) == rb - ra)
    cost_a, cost_b = ra + n * la, rb + n * lb
    assert proved(given + [n < star], cost_a >= cost_b)
    assert proved(given + [n > star], cost_a <= cost_b)
    assert proved(given + [n == star], cost_a < cost_b)
    assert proved(given + [n == star], cost_a > cost_b)


def test_read_cold():
    """A reader making a change reads its read set less what they remember,
    so a warm reader pays no more than a cold one, whose cost depends on no
    one's memory: reading cold is the read term, not another quality. Over
    every read set and memory of up to six things."""
    things = 6
    for read_set in range(1 << things):
        cold = bin(read_set).count("1")
        for memory in range(1 << things):
            warm = bin(read_set & ~memory).count("1")
            assert warm <= cold
            assert (warm == cold) == (read_set & memory == 0)
