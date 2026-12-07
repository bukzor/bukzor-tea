import sys
from dataclasses import dataclass, make_dataclass
from types import ModuleType

import pytest

from . import wire
from .clock import Time
from .sampling import Sampled


class DescribeSame:
    def it_holds_false_unlike_0_and_a_tuple_like_a_list(self):
        assert not wire.same(False, 0)
        assert wire.same((1, "a"), [1, "a"])


@dataclass(frozen=True)
class Point:
    x: int


@dataclass(frozen=True)
class Keys:
    """A value the wire does not write: it holds a frozenset."""

    held: frozenset[str]


class DescribeEncode:
    def it_writes_a_class_as_its_bare_name(self):
        assert wire.encode(Sampled(Time, at=Point)) == {
            "Sampled": {"source": "Time", "at": "Point"}
        }

    def it_refuses_what_it_does_not_write_and_says_what_it_writes(self):
        with pytest.raises(AssertionError, match=r"frozenset\(\{'a'\}\).* writes"):
            _ = wire.encode(Keys(frozenset({"a"})))


class DescribeVocabulary:
    def it_reads_an_instance_of_a_known_class_by_its_bare_name(self):
        known = wire.vocabulary(sys.modules[__name__])

        assert wire.encode(Point(1)) == {"Point": {"x": 1}}
        assert wire.decode({"Point": {"x": 1}}, known) == Point(1)

    def it_refuses_a_name_outside_it_and_says_which(self):
        with pytest.raises(ValueError, match="os.system"):
            _ = wire.decode({"os.system": {}}, wire.vocabulary())

    def it_refuses_two_classes_of_one_name_when_it_is_given(self):
        other = ModuleType("other")
        vars(other)["Point"] = make_dataclass("Point", [("y", int)])

        with pytest.raises(ValueError, match="Point"):
            _ = wire.vocabulary(sys.modules[__name__], other)
