import ast
from collections.abc import Iterable
from textwrap import dedent

from scorer.columns import (
    branches,
    names,
    objects,
    paths,
    row,
    self_reads,
    self_writes,
)
from scorer.components import components
from scorer.parts import Part


def _part(source: str, named: Iterable[str] = ()) -> Part:
    function = ast.parse(dedent(source)).body[0]
    assert isinstance(function, ast.FunctionDef | ast.AsyncFunctionDef), function
    return Part(qualname="m.f", node=function, names=frozenset(named))


def _paths(body: str) -> int:
    """The paths of the one component of a function with `body`."""
    (component,) = components(_part("def f(a, b, c):\n" + body).node)
    return paths(component)


def _one(column: object, source: str) -> int:
    (component,) = components(_part(source).node)
    assert callable(column), column
    value = column(component)
    assert isinstance(value, int), value
    return value


class DescribePaths:
    def it_is_one_through_straight_code(self):
        assert _paths(" x = a\n return x") == 1

    def it_multiplies_branches_that_both_continue(self):
        assert _paths(" if a: x = 1\n if b: x = 2\n return x") == 4

    def it_adds_the_arms_of_an_if(self):
        assert _paths(" if a: x = 1\n elif b: x = 2\n else: x = 3\n return x") == 3

    def it_adds_an_exit_to_what_continues(self):
        assert _paths(" if a: raise E\n return a") == 2

    def it_weights_an_exit_by_the_paths_that_reach_it(self):
        assert _paths(" if a: x = 1\n if b: raise E(x)\n return x") == 4

    def it_counts_the_arms_of_a_match_and_its_fall_through(self):
        assert _paths(" match a:\n  case 1: x = 1\n  case 2: x = 2\n g(x)") == 3
        body = " match a:\n  case 1: x = 1\n  case _: x = 2\n g(x)"
        assert _paths(body) == 2

    def it_adds_the_handlers_of_a_try(self):
        body = " try: x = g(a)\n except E: x = 1\n except F: return\n h(x)"
        assert _paths(body) == 3

    def it_counts_a_loop_as_its_body_taken_or_not(self):
        assert _paths(" for x in a:\n  if x: g(x)") == 3

    def it_counts_a_conditional_expression_as_two(self):
        assert _paths(" return 1 if a else 2") == 2

    def it_counts_a_return_once_though_its_display_is_split(self):
        assert _paths(" if a: raise E\n return a, a") == 2


class DescribeTheCalibrationColumns:
    def it_counts_branch_points(self):
        source = """
            def f(a):
                if isinstance(a, int):
                    return [x for x in a if x]
                return 1 if a else 2
        """
        assert _one(branches, source) == 4

    def it_counts_mentions_of_object(self):
        assert _one(objects, "def f(a: object, b: object):\n return g(a, b)") == 0
        assert _one(objects, "def f(a):\n return cast(object, a)") == 1

    def it_counts_attributes_of_self_read(self):
        assert _one(self_reads, "def f(self):\n return self.a + self.a + self.b") == 2


class DescribeSelfWrites:
    def it_counts_attributes_of_self_assigned(self):
        source = "def f(self):\n self.a = 1\n self.a += self.b\n self.c: int = 0"
        assert len(components(_part(source).node)) == 2
        part = _part("def f(self, x):\n self.a = x\n self.a += x\n self.c: int = x")
        (component,) = components(part.node)
        assert self_writes(component) == 2


class DescribeNames:
    def it_counts_what_the_part_names(self):
        assert names(_part("def f(): pass", frozenset({"m.g", "m.h"}))) == 2


class DescribeRow:
    def it_sums_paths_by_assignments_over_components_plus_names(self):
        source = """
            def f(self, a, b):
                if a:
                    self.x = 1
                self.y = b
                print("hi")
        """
        result = row(_part(source, frozenset({"m.g"})))
        assert result.qualname == "m.f"
        assert result.columns["paths"] == 2 + 1 + 1
        assert result.columns["self_writes"] == 2
        assert result.columns["names"] == 1
        assert result.score == 2 * 2 + 1 * 2 + 1 * 1 + 1

    def it_names_every_column(self):
        assert set(row(_part("def f(): pass")).columns) == {
            "paths",
            "self_writes",
            "branches",
            "objects",
            "self_reads",
            "names",
        }
