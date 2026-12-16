"""Expected failures: the attacks that show a break on the round 1 baseline.

[!DRAFT] agent-authored 2026-12-15, unit 004 of the trust plan, vetoable.

An attack in `test_attack_a_*.py` or `test_attack_b_*.py` passes iff its claim
held. The ones listed here fail on the baseline, because the process breaks
its claim there: each is marked `xfail`, strict, with the claim and severity
the attack's own docstring names, so that `uv run cases machinery` is green on
the baseline and a fix turns the attack's failure into an unexpected pass. An
unexpected pass fails the suite until its entry is deleted here. The attack
files are as their attackers committed them, so the marks live in this table
only. An attack not listed here passed on the baseline.

`pytest --runxfail` ignores these marks and reports each attack as it is.

[!DRAFT] agent-authored 2026-12-16, unit 031 of the trust plan, vetoable. The attacks that could
only fail on correct code (a fixture that required the harm, so they were marked non-strict) are
deleted; each `test_restated_attack_*` file is the one that stays, and passes iff its claim held.
"""

import pytest

# test file -> (claim, severity). Every test of the file fails on the baseline,
# unless FAILING_SEEDS says which parametrized ones do.
BREAKS: dict[str, tuple[str, str]] = {
    # The eleven round 1 breaks were listed here until unit 031 deleted their attack files
    # (their `test_restated_attack_*` twins hold the claims); the eight breaks round 2's live
    # attackers found (`process-trust.kb/seeds-3.md`, unit 022) until unit 024 fixed them.
}

# For a parametrized attack, the parametrizations (`[id]`) that fail on the
# baseline; the others held. None is listed now.
FAILING_SEEDS: dict[str, frozenset[str]] = {}

# Breaks found by one test of a file whose other tests held: "stem::test" -> (claim, severity).
# Marked strict, as `BREAKS` marks a file.
TEST_BREAKS: dict[str, tuple[str, str]] = {}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if not isinstance(item, pytest.Function):
            continue
        stem = item.path.stem
        if (broken := TEST_BREAKS.get(f"{stem}::{item.originalname}")) is not None:
            item.add_marker(pytest.mark.xfail(strict=True, reason=", ".join(broken)))
            continue
        if stem not in BREAKS:
            continue
        seeds = FAILING_SEEDS.get(stem)
        if seeds is not None and item.name.removeprefix(item.originalname) not in seeds:
            continue
        claim, severity = BREAKS[stem]
        item.add_marker(pytest.mark.xfail(strict=True, reason=f"{claim}, {severity}"))
