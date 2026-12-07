"""A package's parts, each a function or method, and what each names."""

import ast
from collections.abc import Mapping
from dataclasses import dataclass

type Function = ast.FunctionDef | ast.AsyncFunctionDef


@dataclass(frozen=True)
class Part:
    """A function or method: the unit scored.

    `qualname` is `module.function` or `module.Class.method`, where `module` is
    the module's path in the package, dotted, without `.py`. A nested function
    or lambda belongs to the part that encloses it.

    `names` holds the qualnames of the package's definitions (functions,
    methods, classes, type aliases, module-level names) that it names, resolved
    by scope: a parameter or local shadows a definition of the same name;
    `self.f` resolves to the method or attribute `f` of its class; an import
    from within the package, absolute or relative, and a re-export, resolve to
    the definition. A name the syntax cannot resolve (an attribute of a value of
    unknown type, a name from outside the package) is left out.
    """

    qualname: str
    node: Function
    names: frozenset[str]


def parts(package: str, sources: Mapping[str, str]) -> list[Part]:
    """The parts of a package, in source order of modules sorted by path.

    `package` is the package's import name (`tea`); `sources` maps each module's
    path relative to the package root (`pump.py`, `sub/x.py`) to its source.
    """
    raise NotImplementedError
