"""A host module that several tests share: the doubler."""

from ..core.core import Give
from ..core.fixtures import Double, Doubled
from .hosting import Performer


def doubles(caused: Double, give: Give) -> None:
    give(Doubled(caused.n, 2 * caused.n))


DOUBLER = Performer(Double, doubles)
"""The host module that doubles."""
