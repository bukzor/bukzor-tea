import re
from typing import Protocol

import pytest

from .changes import Show
from .fixtures import Poke, Tick
from .machine import Each
from .par import First
from .testing import gives


class Numbered(Protocol):
    """What has a number: a protocol, which `isinstance` refuses."""

    n: int


class DescribeEach:
    def it_gives_at_each_event_just_what_it_matches(self):
        each, events = Each(Tick), (Tick(1), Poke(), Tick(2))

        assert gives(each, events) == [Tick(1), Tick(2)]

    @pytest.mark.parametrize(
        "form", [First, Show[int], Numbered], ids=["place", "generic", "protocol"]
    )
    def it_refuses_a_class_of_no_events_naming_it(self, form: type[object]):
        with pytest.raises(AssertionError, match=re.escape(repr(form))):
            _ = Each(form)
