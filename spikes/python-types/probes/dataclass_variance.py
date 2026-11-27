"""Expected to fail: shows where pyright and mypy disagree. See README."""

from dataclasses import dataclass
from typing import NamedTuple


@dataclass(frozen=True)
class A[V]:
    value: V


class B[V](NamedTuple):
    value: V


def a(x: A[int]) -> A[object]:
    return x


def b(x: B[int]) -> B[object]:
    return x
