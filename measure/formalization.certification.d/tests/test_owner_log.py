"""OWNER_LOG: `clean-room/procedure.md` item 11 on paper. The 28 owner
verdicts against two blind classes of dominance or trade-off
(`dominance.rule.md`; `dominance.d/`), by the weight fixed before the join
(`formalization.cost-of-change.plan.md`) and the join committed before it
ran (`item11.py`, 58c1a4c). No agent has run: these are the paper's
findings, for agents to check.
"""

from item11 import marks

from .test_price_cone import DATA

ROOT = DATA / "dominance.d"
OUTS = ("out-1", "out-2")

WHOLES = {
    "held-out/whole-or-split--2x2-chained",
    "held-out/whole-or-split--2x2-product",
    "held-out/whole-or-split--2x2-one-record",
    "held-out/whole-or-split--3x3-chained",
    "premise-test/whole-or-split--2x2-sum--whole-codebase",
}


def by_mark(out: str) -> dict[str, set[str]]:
    _, rows, _ = marks(ROOT, out)
    found: dict[str, set[str]] = {}
    for pair, _, _, _, mark in rows:
        found.setdefault(mark.split(" at ")[0], set()).add(pair)
    return found


def test_owner_log():
    """With the owner on 13 and 14 of the 28. Both class as dominance the
    two moves the owner called equal, `restated-or-shared--2-users` and
    `special-or-general--2-rules`: candidates for a re-read in disguise,
    once agents confirm them."""
    right = {}
    for out in OUTS:
        found = by_mark(out)
        right[out] = len(found.get("agrees", set()) | found.get("ranked", set()))
        assert {
            "moves/equal/restated-or-shared--2-users",
            "moves/equal/special-or-general--2-rules",
        } <= found["CONTRADICTS"]
    assert right == {"out-1": 13, "out-2": 14}


def test_owner_log__small_wholes():
    """Every small whole the owner chose as the whole codebase, both
    classes find split cheaper to change at n = 0: the 2 by 2 chained,
    product and one-record, the 3 by 3 chained, and the premise test's
    sum. READS_2's locals check found the same."""
    for out in OUTS:
        assert WHOLES <= by_mark(out)["NOT RANKED"]


def test_owner_log__shared_n():
    """No one n ranks every trade-off verdict given with callers unknown.
    The n ranking most is 3 by one class and 4 by the other; both miss the
    bundle split as a library and the flag lowered to two of three, which
    no n ranks, its trade-off turning on no leak."""
    for out, best in zip(OUTS, (3, 4)):
        n, _, _ = marks(ROOT, out)
        assert n == best
        assert {
            "reads-1/bundle-or-split--3-users-need-both--library",
            "moves/lift-or-lower/lower-bad-flag--2-of-3",
        } <= by_mark(out)["NOT RANKED"]
