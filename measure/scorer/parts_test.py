from collections.abc import Mapping
from textwrap import dedent

from .parts import parts


def names(sources: Mapping[str, str]) -> dict[str, set[str]]:
    """Each part's names, by qualname, of the package `pkg`."""
    found = parts("pkg", {path: dedent(source) for path, source in sources.items()})
    return {part.qualname: set(part.names) for part in found}


class DescribeParts:
    def it_lists_functions_and_methods_in_order_of_modules_by_path(self):
        found = parts(
            "pkg",
            {
                "b.py": "def g(): pass\n",
                "a.py": "class C:\n    def m(self): pass\n    def n(self): pass\n",
                "sub/c.py": "def f():\n    def inner(): pass\n",
            },
        )
        assert [p.qualname for p in found] == ["a.C.m", "a.C.n", "b.g", "sub.c.f"]

    def it_names_a_module_level_definition(self):
        got = names(
            {
                "m.py": """
                type Alias = int
                LIMIT = 3
                class C: pass
                def g(): pass
                def f():
                    return g, C, LIMIT, Alias
                """
            }
        )
        assert got["m.f"] == {"m.g", "m.C", "m.LIMIT", "m.Alias"}

    def it_leaves_out_its_own_name(self):
        assert names({"m.py": "def f():\n    return f()\n"})["m.f"] == set()

    def it_leaves_out_builtins_and_outside_imports(self):
        got = names(
            {
                "m.py": """
                import json
                from dataclasses import dataclass
                @dataclass
                class C:
                    def f(self) -> object:
                        return json.dumps(len(()))
                """
            }
        )
        assert got["m.C.f"] == set()


class DescribeShadowing:
    def it_shadows_a_definition_by_a_parameter(self):
        got = names(
            {
                "m.py": """
                def gives(): pass
                class SyncPerformer:
                    def __init__(self, gives):
                        def asking(caused):
                            return gives(caused)
                """
            }
        )
        assert got["m.SyncPerformer.__init__"] == set()

    def it_shadows_by_locals_of_every_kind(self):
        got = names(
            {
                "m.py": """
                def a(): pass
                def b(): pass
                def c(): pass
                def d(): pass
                def e(): pass
                def f(): pass
                def h(): pass
                def part(x):
                    a = 1
                    for b in x: pass
                    with x as c: pass
                    try: pass
                    except Exception as d: pass
                    match x:
                        case [e, *f]: pass
                        case {**h}: pass
                    return a, b, c, d, e, f, h
                """
            }
        )
        assert got["m.part"] == set()

    def it_shadows_by_comprehension_targets_in_the_comprehension_only(self):
        got = names(
            {
                "m.py": """
                def x(): pass
                def inside(xs):
                    return [x for x in xs]
                def outside(xs):
                    return [0 for x in xs], x
                """
            }
        )
        assert got["m.inside"] == set()
        assert got["m.outside"] == {"m.x"}

    def it_does_not_shadow_by_a_class_body_in_its_methods(self):
        got = names(
            {
                "m.py": """
                def y(): pass
                def part():
                    class Local:
                        y = 1
                        def method(self):
                            return y
                """
            }
        )
        assert got["m.part"] == {"m.y"}

    def it_shadows_by_a_nested_scope_inside_it_only(self):
        got = names(
            {
                "m.py": """
                def x(): pass
                def y(): pass
                def part():
                    def inner(x):
                        return x, y
                    lam = lambda y: y
                    return x, inner, lam
                """
            }
        )
        assert got["m.part"] == {"m.x", "m.y"}

    def it_follows_global_to_the_module(self):
        got = names(
            {
                "m.py": """
                COUNT = 0
                def part():
                    global COUNT
                    COUNT = 1
                """
            }
        )
        assert got["m.part"] == {"m.COUNT"}

    def it_counts_no_type_parameter(self):
        got = names(
            {
                "m.py": """
                class T: pass
                class Box[T]:
                    def get[U](self, u: U) -> T: ...
                def first[T](xs: list[T]) -> T: ...
                """
            }
        )
        assert got["m.Box.get"] == set()
        assert got["m.first"] == set()


class DescribeAnnotationsAndDecorators:
    def it_names_what_they_name(self):
        got = names(
            {
                "m.py": """
                class In: pass
                class Out: pass
                def deco(f): return f
                DEFAULT = In()
                @deco
                def part(x: In = DEFAULT) -> Out: ...
                """
            }
        )
        assert got["m.part"] == {"m.In", "m.Out", "m.deco", "m.DEFAULT"}


class DescribeSelf:
    def it_names_the_class_own_method_and_attributes(self):
        got = names(
            {
                "m.py": """
                class C:
                    field: int
                    LIMIT = 3
                    def __init__(self):
                        self.state = 0
                    def other(self): pass
                    def part(self):
                        return self.field, self.LIMIT, self.state, self.other()
                """
            }
        )
        assert got["m.C.part"] == {"m.C.field", "m.C.LIMIT", "m.C.state", "m.C.other"}
        assert got["m.C.__init__"] == {"m.C.state"}

    def it_names_through_a_base_class_of_the_package(self):
        got = names(
            {
                "base.py": """
                class Base[T]:
                    def __init__(self): self.modules = ()
                    def perform(self): pass
                """,
                "m.py": """
                from .base import Base
                class C[T](Base[T]):
                    def __init__(self):
                        super().__init__()
                    def part(self):
                        return self.perform(), self.modules
                """,
            }
        )
        assert got["m.C.part"] == {"base.Base.perform", "base.Base.modules"}
        assert got["m.C.__init__"] == {"base.Base.__init__"}

    def it_finds_self_inside_a_nested_function(self):
        got = names(
            {
                "m.py": """
                class C:
                    def other(self): pass
                    def part(self):
                        def inner(): return self.other()
                """
            }
        )
        assert got["m.C.part"] == {"m.C.other"}

    def it_leaves_out_what_the_class_does_not_define(self):
        got = names(
            {
                "m.py": """
                def append(): pass
                class C:
                    def part(self):
                        self.queue.append(1)
                """
            }
        )
        assert got["m.C.part"] == set()

    def it_takes_a_static_method_first_parameter_as_a_plain_one(self):
        got = names(
            {
                "m.py": """
                class C:
                    def other(self): pass
                    @staticmethod
                    def part(x):
                        return x.other
                """
            }
        )
        assert got["m.C.part"] == set()

    def it_takes_a_class_method_first_parameter_as_the_class(self):
        got = names(
            {
                "m.py": """
                class C:
                    def other(self): pass
                    @classmethod
                    def part(cls):
                        return cls.other
                """
            }
        )
        assert got["m.C.part"] == {"m.C.other"}


class DescribeImports:
    def it_resolves_relative_and_absolute_from_imports(self):
        got = names(
            {
                "a.py": "class X: pass\nclass Y: pass\n",
                "sub/b.py": "class Z: pass\n",
                "sub/c.py": """
                from .b import Z
                from ..a import X
                from pkg.a import Y
                def part(): return X, Y, Z
                """,
            }
        )
        assert got["sub.c.part"] == {"a.X", "a.Y", "sub.b.Z"}

    def it_resolves_a_re_export_to_the_definition(self):
        got = names(
            {
                "__init__.py": "",
                "machine.py": "class Machine: pass\n",
                "tea.py": "from .machine import Machine as Machine\n",
                "use.py": """
                from pkg import tea
                from pkg.tea import Machine
                def part(): return tea.Machine, Machine
                """,
            }
        )
        assert got["use.part"] == {"machine.Machine"}

    def it_resolves_imported_modules(self):
        got = names(
            {
                "m.py": "def f(): pass\n",
                "sub/n.py": "def g(): pass\n",
                "use.py": """
                import pkg.m as m
                import pkg.sub.n
                from . import m as m2
                def part(): return m.f, pkg.sub.n.g, m2.f
                """,
            }
        )
        assert got["use.part"] == {"m.f", "sub.n.g"}

    def it_resolves_an_import_inside_the_part(self):
        got = names(
            {
                "m.py": "def f(): pass\n",
                "use.py": """
                def f(): pass
                def part():
                    from .m import f
                    return f
                """,
            }
        )
        assert got["use.part"] == {"m.f"}

    def it_names_a_class_member_through_its_class(self):
        got = names(
            {
                "m.py": "class C:\n    def method(self): pass\n",
                "use.py": "from .m import C\ndef part(): return C.method\n",
            }
        )
        assert got["use.part"] == {"m.C", "m.C.method"}

    def it_survives_a_cycle_of_re_exports(self):
        got = names(
            {
                "a.py": "from .b import X as X\n",
                "b.py": "from .a import X as X\n",
                "use.py": "from .a import X\ndef part(): return X\n",
            }
        )
        assert got["use.part"] == set()
