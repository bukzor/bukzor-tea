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

    def it_counts_a_loop_as_its_bodys_cases(self):
        assert _paths(" for x in a:\n  if x: g(x)") == 2

    def it_counts_a_search_as_found_or_not(self):
        assert _paths(" for x in a:\n  if x: return x\n return None") == 2

    def it_counts_a_conditional_expression_as_two(self):
        assert _paths(" return 1 if a else 2") == 2

    def it_counts_a_return_once_though_its_display_is_split(self):
        assert _paths(" if a: raise E\n return a, a") == 2

    def it_adds_a_continue_in_a_loop_like_an_exit(self):
        assert _paths(" for x in a:\n  if x: continue\n  if b: g()") == 3

    def it_adds_a_break_in_a_loop_like_an_exit(self):
        assert _paths(" while a:\n  if b: break\n  if c: g()\n h(a)") == 3

    def it_continues_after_the_loop_a_continue_leaves(self):
        assert _paths(" for x in a:\n  if x: continue\n if b: g(x)") == 4

    def it_keeps_an_inner_loops_continue_inside_it(self):
        body = " for x in a:\n  for y in x:\n   if y: continue\n  if b: g()"
        assert _paths(body) == 2 * 2

    def it_counts_a_filtered_comprehension_as_the_loop_it_abbreviates(self):
        loop = " for x in a:\n  if x: g(x)"
        assert _paths(" list(g(x) for x in a if x)") == _paths(loop) == 2

    def it_counts_a_comprehensions_generators_as_nested_loops(self):
        loop = " for x in a:\n  for y in x: g(y)"
        assert _paths(" [g(y) for x in a for y in x]") == _paths(loop) == 1

    def it_counts_a_comprehension_in_anothers_element_within_it(self):
        loop = " for x in a:\n  for y in x:\n   g(y if b else c)"
        assert _paths(" [[g(y if b else c) for y in x] for x in a]") == _paths(loop)

    def it_multiplies_by_the_comprehensions_a_statement_holds(self):
        assert _paths(" g([x for x in a if x], {y for y in b if y})") == 2 * 2

    def it_counts_no_comprehension_inside_a_lambda(self):
        assert _paths(" g(lambda: [x for x in a if x])") == 1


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
        assert _one(self_writes, "def f(self, x):\n self.a = self.c = x") == 2

    def it_counts_a_write_once_per_path_through_it(self):
        assert _one(self_writes, "def f(self, a):\n if a: g()\n self.x = a") == 2

    def it_weighs_only_the_paths_a_write_is_on(self):
        source = "def f(self, a, b):\n if a: g()\n if b: return\n self.x = a"
        assert _one(self_writes, source) == 2

    def it_counts_a_write_on_an_exiting_path(self):
        source = "def f(self, a):\n if a:\n  self.x = a\n  return\n g()"
        assert _one(self_writes, source) == 1

    def it_counts_each_write_in_a_statement_on_its_paths(self):
        assert _one(self_writes, "def f(self, a):\n self.x = 1 if a else 2") == 2


class DescribeNames:
    def it_counts_what_the_part_names(self):
        assert names(_part("def f(): pass", frozenset({"m.g", "m.h"}))) == 2


class DescribeRow:
    def it_sums_paths_and_their_writes_plus_names(self):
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
        assert result.score == (2 + 1) + (1 + 1) + (1 + 0) + 1

    def it_names_every_column(self):
        assert set(row(_part("def f(): pass")).columns) == {
            "paths",
            "self_writes",
            "branches",
            "objects",
            "self_reads",
            "names",
        }
