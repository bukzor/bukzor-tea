"""A package's rows, from its sources."""

from collections.abc import Mapping

from .columns import Row, row
from .parts import parts


def score(package: str, sources: Mapping[str, str]) -> list[Row]:
    """A row per part. A package's score is the sum of its rows' scores."""
    return [row(part) for part in parts(package, sources)]
