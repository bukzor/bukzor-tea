"""The two properties any approximation of the target must keep, from the brief
(`.claude/todo.kb/2026-12-07-000-...`, "What is measured"): merging parts that
share nothing never lowers the score, splitting a part that tells apart a
product lowers it, and moving a concern whole between parts leaves it alone.

Each case is a pair of small packages, before and after, and compares their
totals only, so that it holds of any scorer that measures what the brief means.
"""

from textwrap import dedent

from scorer.score import score


def total(source: str) -> int:
    """The score of a one-module package whose module is `source`."""
    return sum(row.score for row in score("example", {"example.py": dedent(source)}))


class DescribeMergingPartsThatShareNothing:
    APART: str = """
        def area(width: int, height: int) -> int:
            return width * height

        def greeting(name: str) -> str:
            return "Hello, " + name
    """

    def it_does_not_lower_the_score_as_one_function_doing_both(self):
        merged = """
            def both(width: int, height: int, name: str) -> tuple[int, str]:
                return width * height, "Hello, " + name
        """
        assert total(merged) >= total(self.APART), (total(merged), total(self.APART))

    def it_does_not_lower_the_score_as_one_function_doing_either(self):
        merged = """
            from typing import Literal

            def compute(
                which: Literal["area", "greeting"], width: int, height: int, name: str
            ) -> int | str:
                if which == "area":
                    return width * height
                else:
                    return "Hello, " + name
        """
        assert total(merged) >= total(self.APART), (total(merged), total(self.APART))

    def it_does_not_lower_the_score_as_one_class_holding_both(self):
        apart = """
            class Counter:
                def __init__(self) -> None:
                    self.count = 0

                def increment(self) -> None:
                    self.count += 1

            class Log:
                def __init__(self) -> None:
                    self.lines: list[str] = []

                def write(self, line: str) -> None:
                    self.lines.append(line)
        """
        merged = """
            class CounterAndLog:
                def __init__(self) -> None:
                    self.count = 0
                    self.lines: list[str] = []

                def increment(self) -> None:
                    self.count += 1

                def write(self, line: str) -> None:
                    self.lines.append(line)
        """
        assert total(merged) >= total(apart), (total(merged), total(apart))


class DescribeSplittingAPartThatTellsApartAProduct:
    def it_lowers_the_score_along_a_cut_that_little_crosses(self):
        """Three by three: at two by two the composing part costs what the
        split saves, by the target as much as by any model (`../README.md`)."""
        whole = """
            from typing import Literal

            def report(
                temperature: float,
                unit: Literal["C", "F", "K"],
                wind: float,
                wind_unit: Literal["kmh", "mph", "ms"],
            ) -> str:
                if unit == "F":
                    celsius = (temperature - 32) * 5 / 9
                elif unit == "K":
                    celsius = temperature - 273.15
                else:
                    celsius = temperature
                if wind_unit == "mph":
                    kmh = wind * 1.609
                elif wind_unit == "ms":
                    kmh = wind * 3.6
                else:
                    kmh = wind
                return f"{celsius:.0f}C, wind {kmh:.0f} km/h"
        """
        split = """
            from typing import Literal

            def to_celsius(temperature: float, unit: Literal["C", "F", "K"]) -> float:
                if unit == "F":
                    return (temperature - 32) * 5 / 9
                elif unit == "K":
                    return temperature - 273.15
                else:
                    return temperature

            def to_kmh(wind: float, wind_unit: Literal["kmh", "mph", "ms"]) -> float:
                if wind_unit == "mph":
                    return wind * 1.609
                elif wind_unit == "ms":
                    return wind * 3.6
                else:
                    return wind

            def report(celsius: float, kmh: float) -> str:
                return f"{celsius:.0f}C, wind {kmh:.0f} km/h"
        """
        assert total(split) < total(whole), (total(split), total(whole))


class DescribeMovingAConcernWholeBetweenParts:
    """The concern is the check on `name`, the same code in either part. Since
    neither direction may lower the score, the two packages score the same."""

    IN_THE_HEAVIER: str = """
        class EmptyName(ValueError):
            pass

        def load(line: str) -> tuple[str, int]:
            name, age = line.split(",")
            if not name:
                raise EmptyName(name)
            if not age.isdigit():
                raise ValueError(line)
            return name, int(age)

        def greet(name: str) -> str:
            return "Hello, " + name
    """
    IN_THE_LIGHTER: str = """
        class EmptyName(ValueError):
            pass

        def load(line: str) -> tuple[str, int]:
            name, age = line.split(",")
            if not age.isdigit():
                raise ValueError(line)
            return name, int(age)

        def greet(name: str) -> str:
            if not name:
                raise EmptyName(name)
            return "Hello, " + name
    """

    def it_does_not_lower_the_score_from_the_heavier_part_to_the_lighter(self):
        before, after = total(self.IN_THE_HEAVIER), total(self.IN_THE_LIGHTER)
        assert after >= before, (after, before)

    def it_does_not_lower_the_score_from_the_lighter_part_to_the_heavier(self):
        before, after = total(self.IN_THE_LIGHTER), total(self.IN_THE_HEAVIER)
        assert after >= before, (after, before)
