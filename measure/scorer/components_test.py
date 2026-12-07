import ast
from textwrap import dedent

from scorer.components import components


def _components(source: str) -> list[list[str]]:
    """Each component of the first function in `source`, as unparsed statements."""
    function = ast.parse(dedent(source)).body[0]
    assert isinstance(function, ast.FunctionDef | ast.AsyncFunctionDef), function
    return [[ast.unparse(stmt) for stmt in c] for c in components(function)]


class DescribeComponents:
    def it_separates_statements_that_share_nothing(self):
        assert _components("def f(a, b):\n g(a)\n h(b)") == [["g(a)"], ["h(b)"]]

    def it_has_none_for_a_docstring_or_pass(self):
        assert _components("def f():\n 'doc'\n pass\n ...") == []

    class WhenSharingData:
        def it_joins_a_reader_to_the_writer_of_a_local(self):
            assert _components("def f():\n y = g()\n h(y)") == [["y = g()", "h(y)"]]

        def it_joins_two_readers_of_a_parameter(self):
            assert _components("def f(a):\n g(a)\n h(a)") == [["g(a)", "h(a)"]]

        def it_joins_through_an_attribute_of_self(self):
            source = "def f(self):\n self.n = 1\n g(self.n)"
            assert _components(source) == [["self.n = 1", "g(self.n)"]]

        def it_separates_two_attributes_of_self(self):
            source = "def f(self):\n self.a = 1\n self.b = 2"
            assert _components(source) == [["self.a = 1"], ["self.b = 2"]]

        def it_does_not_join_through_a_global(self):
            assert _components("def f():\n g(K)\n h(K)") == [["g(K)"], ["h(K)"]]

        def it_does_not_join_through_a_comprehension_variable(self):
            source = "def f():\n g([x for x in X])\n h([x for x in Y])"
            assert len(_components(source)) == 2

        def it_joins_through_a_closure(self):
            source = "def f(a):\n def k():\n  return a\n g(a)"
            assert len(_components(source)) == 1

    class WhenABranchGoverns:
        def it_joins_what_one_branch_governs(self):
            source = "def f(a):\n if a:\n  print('x')\n  print('y')"
            assert len(_components(source)) == 1

        def it_joins_what_follows_an_early_exit(self):
            source = "def f(a):\n if a:\n  return\n print('x')"
            assert len(_components(source)) == 1

        def it_joins_what_follows_a_raise(self):
            source = "def f(a):\n if a:\n  raise E\n print('x')"
            assert len(_components(source)) == 1

        def it_does_not_count_a_return_in_a_nested_function_as_an_exit(self):
            source = "def f():\n def k():\n  return 1\n print('x')"
            assert len(_components(source)) == 2

        def it_does_not_join_what_follows_a_branch_without_exit(self):
            source = "def f(a):\n if a:\n  g()\n print('x')"
            assert len(_components(source)) == 2

    class WhenGivingToAnOutput:
        def it_joins_two_yields(self):
            assert _components("def f(a, b):\n yield a\n yield b") == [
                ["yield a", "yield b"]
            ]

        def it_splits_a_returned_tuple_display(self):
            assert _components("def f(a, b):\n return g(a), h(b)") == [
                ["return g(a)"],
                ["return h(b)"],
            ]

        def it_splits_a_yielded_tuple_display(self):
            assert _components("def f(a, b):\n yield (g(a), h(b))") == [
                ["yield g(a)"],
                ["yield h(b)"],
            ]

        def it_joins_elements_that_share_data(self):
            assert len(_components("def f(a):\n return g(a), h(a)")) == 1

        def it_joins_an_element_to_the_same_element_elsewhere(self):
            assert _components("def f(a, b, c, d):\n yield a, b\n yield c, d") == [
                ["yield a", "yield c"],
                ["yield b", "yield d"],
            ]

        def it_does_not_split_when_another_yield_is_whole(self):
            source = "def f(a, b, t):\n yield t\n yield a, b"
            assert len(_components(source)) == 1

        def it_keeps_each_dropped_call_apart(self):
            source = "def f():\n print('x')\n print('y')"
            assert _components(source) == [["print('x')"], ["print('y')"]]
