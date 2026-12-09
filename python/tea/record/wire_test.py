import enum
import sys
from dataclasses import dataclass, make_dataclass
from types import ModuleType

import pytest

from ..core.core import Placed, Sampled, Time, key
from . import wire


@dataclass(frozen=True)
class Point:
    x: int


class DescribeSame:
    def it_holds_false_unlike_0_and_a_tuple_like_a_list(self):
        assert not wire.same(False, 0)
        assert wire.same((1, "a"), [1, "a"])

    def it_agrees_with_the_run_where_the_wire_writes_both(self):
        """Of values built of every kind the wire writes, of no two classes of
        one name: the run's equality (`key`) and `same` hold the same pairs.
        """
        leaves = (None, False, True, 0, 1, 2, "", "1", Point, Time)
        nested = ((), (1,), (True,), [1], ((1,),), (None, "1"), [True, (0,)])
        instances = (
            *(Point(1), Point(True), Point(0), Point(False)),
            *(Placed(0, Point(1)), Placed(0, Point(True)), Placed(1, (Point(1),))),
            *(Sampled(Time, at=Point), Sampled(Point, at=Time)),
        )
        values = (*leaves, *nested, *instances)

        disagree = [
            (a, b)
            for a in values
            for b in values
            if wire.same(a, b) != (key(a) == key(b))
        ]

        assert disagree == []


class Elsewhere:
    @dataclass(frozen=True)
    class Point:
        """A class of the same bare name as `Point`."""

        y: int


@dataclass(frozen=True)
class Keys:
    """A value the wire does not write: it holds a frozenset."""

    held: frozenset[str]


class DescribeEncode:
    def it_writes_a_class_as_its_bare_name_and_reads_it_back(self):
        sampled = Sampled(Time, at=Point)
        known = wire.Vocabulary({"Sampled": Sampled, "Time": Time, "Point": Point})

        assert wire.encode(sampled) == {
            "Sampled": {"source": {"Time": None}, "at": {"Point": None}}
        }
        assert wire.decode(wire.encode(sampled), known) == sampled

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

        with pytest.raises(ValueError, match="Point.* by its place"):
            _ = wire.vocabulary(sys.modules[__name__], other)

    def it_reads_what_is_in_a_place_in_that_places_vocabulary(self):
        known = wire.Vocabulary(
            {"Placed": Placed},
            (
                wire.Vocabulary({"Point": Point}),
                wire.Vocabulary({"Point": Elsewhere.Point}),
            ),
        )

        pair = (Placed(0, Point(1)), Placed(1, Elsewhere.Point(2)))

        assert wire.decode(wire.encode(pair), known) == pair

    def it_reads_a_name_in_no_place_as_the_one_class_its_places_read_it_as(self):
        point, nothing = wire.Vocabulary({"Point": Point}), wire.Vocabulary({})
        known = wire.Vocabulary({}, (point, wire.Vocabulary({}, (nothing, point))))

        assert wire.decode({"Point": {"x": 1}}, known) == Point(1)

    def it_refuses_a_name_in_no_place_its_places_read_as_two_classes(self):
        known = wire.Vocabulary(
            {},
            (
                wire.Vocabulary({"Point": Point}),
                wire.Vocabulary({"Point": Elsewhere.Point}),
            ),
        )

        with pytest.raises(ValueError, match="Point in no place.* rename one"):
            _ = wire.decode({"Point": {"x": 1}}, known)


class Colour(enum.StrEnum):
    RED = "red"


class Rank(enum.IntEnum):
    FIRST = 1


class DescribeAnEnumsMember:
    """The run tells it from its value, so the wire, which could not write the
    difference, refuses it.
    """

    @pytest.mark.parametrize("member", [Colour.RED, Rank.FIRST])
    def it_is_not_written(self, member: Colour | Rank):
        assert key(member) != key(member.value)
        with pytest.raises(AssertionError, match="the wire writes"):
            _ = wire.encode(member)
        with pytest.raises(AssertionError, match="the wire writes"):
            _ = wire.same(member, member)
