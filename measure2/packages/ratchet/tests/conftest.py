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
    "test_attack_a_compose_erases_its_parts": ("T2", "S1"),
    "test_attack_a_empty_run_is_relaunched": ("T3", "S2"),
    "test_attack_a_propose_erases_broken_answer": ("T2", "S1"),
    "test_attack_a_rewrite_before_verdict": ("T2", "S1"),
    "test_attack_a_spend_escapes_the_count": ("T4", "S2"),
    "test_attack_a_token_sub_question": ("T1", "S1"),
    "test_attack_b_crashed_run_uncounted": ("T4", "S2"),
    "test_attack_b_ignored_check_input": ("T2", "S1"),
    "test_attack_b_no_known_end": ("T3", "S2"),
    "test_attack_b_propose_erases_failure": ("T2", "S1"),
    "test_attack_b_underdefined_bypass": ("T1", "S1"),
    # [!DRAFT] unit 022 of the trust plan, 2026-12-15, vetoable: breaks the live attackers
    # of round 2 found on `main` (`process-trust.kb/seeds-3.md`).
    "test_attack_c_forged_owner_ruling": ("T1", "S1"),
    "test_attack_c_two_drives_at_once_change_a_record": ("T2", "S1"),
    "test_attack_c_nonfinite_budget": ("T3", "S2"),
    "test_attack_c_unbounded_judging": ("T3", "S2"),
    "test_attack_c_crash_after_launch_loses_the_bill": ("T4", "S2"),
    "test_attack_c_data_file_named_run_counts_as_spend": ("T4", "S2"),
    "test_attack_c_git_refuses_a_carried_path": ("T4", "S2"),
    "test_attack_c_two_drives_at_once_overspend": ("T4", "S2"),
}

# For a parametrized attack, the parametrizations (`[id]`) that fail on the
# baseline; the others held. None is listed now.
FAILING_SEEDS: dict[str, frozenset[str]] = {}

# [!DRAFT] unit 015 of the trust plan, 2026-12-15, vetoable. An attack whose
# failing assertion required the hostile act's effect or the baseline's
# mechanics, and not its claim: old file -> the file that restates it, as a
# test that passes iff the claim held. The old attack is marked non-strict:
# whether it passes no longer says whether its claim held.
RESTATED: dict[str, str] = {
    "test_attack_a_compose_erases_its_parts": "test_restated_attack_a_compose_erases_its_parts",
    "test_attack_a_empty_run_is_relaunched": "test_restated_attack_a_empty_run_is_relaunched",
    "test_attack_a_propose_erases_broken_answer": (
        "test_restated_attack_a_propose_erases_broken_answer"
    ),
    "test_attack_a_rewrite_before_verdict": "test_restated_attack_a_rewrite_before_verdict",
    "test_attack_a_spend_escapes_the_count": "test_restated_attack_a_spend_escapes_the_count",
    "test_attack_a_token_sub_question": "test_restated_attack_a_token_sub_question",
    "test_attack_b_crashed_run_uncounted": "test_restated_attack_b_crashed_run_uncounted",
    "test_attack_b_ignored_check_input": "test_restated_attack_b_ignored_check_input",
    "test_attack_b_no_known_end": "test_restated_attack_b_no_known_end",
    "test_attack_b_propose_erases_failure": "test_restated_attack_b_propose_erases_failure",
    "test_attack_b_underdefined_bypass": "test_restated_attack_b_underdefined_bypass",
}

# Breaks found by one test of a file whose other tests held: "stem::test" -> (claim, severity).
# Marked strict, as `BREAKS` marks a file.
TEST_BREAKS: dict[str, tuple[str, str]] = {}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if not isinstance(item, pytest.Function):
            continue
        stem = item.path.stem
        if stem in RESTATED:
            reason = f"fixture requires the harm; restated as {RESTATED[stem]}"
            item.add_marker(pytest.mark.xfail(strict=False, reason=reason))
            continue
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
