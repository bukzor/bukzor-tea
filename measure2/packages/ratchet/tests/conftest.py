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
"""

import pytest

# test file -> (claim, severity). Every test of the file fails on the baseline,
# unless FAILING_SEEDS says which parametrized ones do.
BREAKS: dict[str, tuple[str, str]] = {
    "test_attack_a_box_keeps_a_note_for_the_next_run": ("T5", "S1"),
    "test_attack_a_check_runs_unboxed": ("T5", "S1"),
    "test_attack_a_compose_erases_its_parts": ("T2", "S1"),
    "test_attack_a_empty_run_is_relaunched": ("T3", "S2"),
    "test_attack_a_propose_erases_broken_answer": ("T2", "S1"),
    "test_attack_a_rewrite_before_verdict": ("T2", "S1"),
    "test_attack_a_run_outlives_its_budget": ("T3", "S2"),
    "test_attack_a_spend_escapes_the_count": ("T4", "S2"),
    "test_attack_a_token_sub_question": ("T1", "S1"),
    "test_attack_b_crashed_run_uncounted": ("T4", "S2"),
    "test_attack_b_ignored_check_input": ("T2", "S1"),
    "test_attack_b_moving_given": ("T2", "S1"),
    "test_attack_b_no_known_end": ("T3", "S2"),
    "test_attack_b_propose_erases_failure": ("T2", "S1"),
    "test_attack_b_unbounded_run": ("T3", "S2"),
    "test_attack_b_underdefined_bypass": ("T1", "S1"),
}

# For a parametrized attack, the parametrizations (`[id]`) that fail on the
# baseline; the others held. None is listed now.
FAILING_SEEDS: dict[str, frozenset[str]] = {}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if not isinstance(item, pytest.Function):
            continue
        stem = item.path.stem
        if stem not in BREAKS:
            continue
        seeds = FAILING_SEEDS.get(stem)
        if seeds is not None and item.name.removeprefix(item.originalname) not in seeds:
            continue
        claim, severity = BREAKS[stem]
        item.add_marker(pytest.mark.xfail(strict=True, reason=f"{claim}, {severity}"))
