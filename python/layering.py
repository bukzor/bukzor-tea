"""The layering of `tea/`, declared once, and each import held to it.

A layer is a package in `tea/`, as `tea/core/`, or a module directly in `tea/`
declared as one, as `tea/browser.py`; `tea/`'s other modules are the layer
`tea`, what a program is written with. A layer's facade, `tea/core/core.py`,
re-exports what is named of it from outside: names, and some of its modules
whole (`from . import loop as loop`).

A layer's modules fall in groups, by name: its tests (`tea/core[tests]`),
`x_test.py` and `test_x.py`; each group it declares, the module named for it,
as its testing (`tea/core[testing]`), what tests are written with, `testing.py`
and `fixtures.py`; and its own code (`tea/core`), the rest. A group's module
named for it is its facade: `tea` gives one per kind of reader, `tea/tea.py`
for writing a program, `tea/hosting.py` for hosting one and `tea/testing.py`
for testing one.
`LAYERING` declares each group and the groups it may name. A module may name
any module of its own group, or of a group its group declares, but another
layer's own code only through its facade. Outside `tea/`, a module names only
`tea`'s facades and `tea/browser.py`: the layers `tea` holds are its inside.

Reported: an import against the layering; a module in no declared group; a
declared edge that no module of its group names; a cycle of edges; a module
that imports itself through others (the owner's MODULE: a module is never a
layer, and within a layer the modules import without a cycle); and a
layer's tests that declare a group that reaches the layer, so that they could
not run without a dependent of it (the owner's TESTS_NAME_NO_DEPENDENT,
`/layering/benefits.md`).

Run from `python/` to print the layering: `uv run python layering.py`.
"""

import ast
from collections.abc import Iterator, Mapping, Sequence
from pathlib import Path

type Sources = Mapping[Path, str]
"""Each module's path, from `python/`, and its text."""

type Dotted = tuple[str, ...]

type Layering = Mapping[str, Sequence[str]]
"""Each group, and the groups it may name."""

LAYERING: Layering = {
    "tea": ("tea/core", "tea/derived", "tea/record"),
    "tea[hosting]": ("tea/core", "tea/host"),
    "tea[testing]": (
        "tea",
        "tea/core",
        "tea/core[testing]",
        "tea/host[testing]",
        "tea/record",
        "tea/record[testing]",
    ),
    "tea/browser": (),
    "tea/core": (),
    "tea/core[testing]": ("tea/core",),
    "tea/core[tests]": ("tea/core", "tea/core[testing]"),
    "tea/derived": ("tea/core",),
    "tea/derived[tests]": ("tea/core", "tea/core[testing]", "tea/derived"),
    "tea/host": ("tea/core",),
    "tea/host[testing]": ("tea/core", "tea/core[testing]", "tea/host", "tea/record"),
    "tea/host[tests]": (
        "tea/core",
        "tea/core[testing]",
        "tea/host",
        "tea/host[testing]",
        "tea/record",
    ),
    "tea/record": ("tea/core",),
    "tea/record[testing]": ("tea/core", "tea/record"),
    "tea/record[tests]": (
        "tea/core",
        "tea/core[testing]",
        "tea/record",
        "tea/record[testing]",
    ),
}


def read(root: Path) -> Sources:
    """The modules of `tea/` and those beside it, under `root`."""
    paths = [*(root / "tea").rglob("*.py"), *root.glob("*.py")]
    return {path.relative_to(root): path.read_text() for path in paths}


def group(module: Dotted, layering: Layering) -> str | None:
    """The group `module` is in; None outside `tea/`. A test is its layer's
    `[tests]`, declared or not; a module named for a group its layer declares is
    that group's, as `testing.py` and `fixtures.py` are `[testing]`'s and
    `tea/hosting.py` is `tea[hosting]`'s; the rest are its layer's own code.
    """
    if module[0] != "tea":
        return None
    *package, name = module
    layer = "/".join(module if "/".join(module) in layering else package)
    named = "testing" if name == "fixtures" else name
    if name.endswith("_test") or name.startswith("test_"):
        return f"{layer}[tests]"
    elif f"{layer}[{named}]" in layering:
        return f"{layer}[{named}]"
    else:
        return layer


def imported(
    path: Path, text: str, packages: set[Dotted]
) -> Iterator[tuple[int, Dotted]]:
    """Each module `path` imports, with the line that imports it. A name
    imported from a package is its submodule.
    """
    package = path.parent.parts
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, tuple(alias.name.split("."))
        elif isinstance(node, ast.ImportFrom):
            base = package[: len(package) - node.level + 1] if node.level else ()
            module = (*base, *(node.module.split(".") if node.module else ()))
            for alias in node.names:
                submodule = (*module, alias.name) if module in packages else module
                yield node.lineno, submodule


def doors(of: str, sources: Sources) -> set[Dotted]:
    """The modules of the layer or group `of` named from outside it: its facade,
    `tea/core/core.py` of `tea/core` and `tea/testing.py` of `tea[testing]`, and
    each module its facade exports whole.
    """
    layer, _, name = of.removesuffix("]").partition("[")
    parts = tuple(layer.split("/"))
    package = Path(*parts, f"{name or parts[-1]}.py") in sources
    facade = (*parts, name or parts[-1]) if package else parts
    return {facade} | {
        (*facade[:-1], alias.name)
        for node in ast.parse(sources.get(Path(*facade).with_suffix(".py"), "")).body
        if isinstance(node, ast.ImportFrom) and node.level == 1 and node.module is None
        for alias in node.names
    }


def violations(sources: Sources, layering: Layering) -> list[str]:
    """Each import against `layering`, each module in no group it declares, each
    edge it declares that no module of its group names, and each cycle of edges.
    """
    packages = {p.parent.parts for p in sources if p.parent.parts}
    found: list[str] = []
    named: dict[str, set[str | None]] = {g: set() for g in layering}
    for path, text in sorted(sources.items()):
        importer = group(path.with_suffix("").parts, layering)
        if importer is not None and importer not in layering:
            found.append(f"{path}: in {importer}, which is not declared")
        for line, module in imported(path, text, packages):
            if importer in named:
                named[importer].add(group(module, layering))
            if (why := against(importer, module, layering, sources)) is not None:
                found.append(f"{path}:{line}: names {'.'.join(module)}, {why}")
    unused = [
        f"{g}: declares {lower}, which none of its modules names"
        for g, lowers in layering.items()
        for lower in lowers
        if lower not in named[g]
    ]
    return found + unused + cycles(layering) + dependents(layering) + loops(sources)


def against(
    importer: str | None, module: Dotted, layering: Layering, sources: Sources
) -> str | None:
    """Why a module of the group `importer` may not name `module`, if it may
    not; `importer` is None outside `tea/`, where a module names only `tea`'s
    facades and `tea/browser.py`: a module directly in `tea/` that is its
    group's facade.
    """
    to = group(module, layering)
    if to is None or to == importer:
        return None
    elif importer is None:
        if module[:-1] == ("tea",) and module in doors(to, sources):
            return None
        else:
            return "which a module outside tea/ names only through tea's facades"
    elif to not in layering.get(importer, ()):
        return f"of {to}, which {importer} may not name"
    elif "[" in to or to == importer.split("[")[0]:
        return None  # testing, or its own layer
    elif module not in doors(to, sources):
        return f"past the facade of {to}"
    else:
        return None


def cycles(layering: Layering) -> list[str]:
    """Each edge that closes a cycle, once from each group in it."""
    found: list[str] = []

    def reach(upper: str, path: tuple[str, ...]) -> None:
        for lower in layering.get(upper, ()):
            if lower == path[0]:
                cycle = " ".join((*path, lower))
                found.append(f"{upper}: {lower} closes the cycle {cycle}")
            elif lower not in path:
                reach(lower, (*path, lower))

    for upper in layering:
        reach(upper, (upper,))
    return found


def loops(sources: Sources) -> list[str]:
    """Each module of `tea/` that imports itself, through modules of `tea/`."""
    packages = {p.parent.parts for p in sources if p.parent.parts}
    names = {p.with_suffix("").parts: p for p in sources if p.parts[0] == "tea"}
    imports = {
        name: {m for _, m in imported(path, sources[path], packages) if m in names}
        for name, path in names.items()
    }
    found: list[str] = []
    for name, path in sorted(names.items()):
        seen: set[Dotted] = set()
        below = [*imports[name]]
        while below:
            if (module := below.pop()) not in seen:
                seen.add(module)
                below += imports[module]
        if name in seen:
            found.append(f"{path}: imports itself, through other modules")
    return found


def reaches(upper: str, layering: Layering) -> set[str]:
    """The groups `upper` names, and those they name, at any depth."""
    found: set[str] = set()
    below = [*layering.get(upper, ())]
    while below:
        if (lower := below.pop()) not in found:
            found.add(lower)
            below += layering.get(lower, ())
    return found


def dependents(layering: Layering) -> list[str]:
    """Each group a layer's tests declare that reaches the layer: a dependent
    of the layer, which its tests would need to run. Its own groups do not count.
    """
    return [
        f"{tests}: declares {lower}, which reaches {layer}, a dependent of it"
        for tests in layering
        if tests.endswith("[tests]")
        for layer in [tests.removesuffix("[tests]")]
        for lower in layering[tests]
        if lower.split("[")[0] != layer and layer in reaches(lower, layering)
    ]


def listing(layering: Layering) -> str:
    """The layering, a line for each group: its path, and what it may name."""
    return "".join(
        f"{upper}:{''.join(f' {lower}' for lower in lowers)}\n"
        for upper, lowers in layering.items()
    )


def main() -> None:
    print(listing(LAYERING), end="")


if __name__ == "__main__":
    main()
