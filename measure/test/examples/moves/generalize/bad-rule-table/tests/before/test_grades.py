import pytest

from pkg.grades import grade


@pytest.mark.parametrize(
    ("score", "letter"),
    [(90, "A"), (89, "B"), (80, "B"), (79, "C"), (70, "C"), (69, "D"), (60, "D"), (59, "F")],
)
def test_r1_each_lower_bound_belongs_to_its_band(score: int, letter: str):
    assert grade(score) == letter


@pytest.mark.parametrize(("score", "letter"), [(100, "A"), (1000, "A"), (0, "F"), (-5, "F")])
def test_r2_no_limit_above_or_below(score: int, letter: str):
    assert grade(score) == letter
