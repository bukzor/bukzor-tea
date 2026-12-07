"""The columns of a part's row, and the composite: the model in `../README.md`."""

from collections.abc import Mapping
from dataclasses import dataclass

from .parts import Part


@dataclass(frozen=True)
class Row:
    """A part's score: each column's value, summed over its components where
    the column is per component, by the column function's name; and the
    composite."""

    qualname: str
    columns: Mapping[str, int]
    score: int


def row(part: Part) -> Row:
    raise NotImplementedError
