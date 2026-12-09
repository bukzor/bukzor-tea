from collections.abc import Callable

RULES: list[tuple[Callable[[int], bool], str]] = [
    (lambda score: score >= 90, "A"),
    (lambda score: score >= 80, "B"),
    (lambda score: score >= 70, "C"),
    (lambda score: score >= 60, "D"),
    (lambda score: True, "F"),
]


def grade(score: int) -> str:
    return next(letter for test, letter in RULES if test(score))
