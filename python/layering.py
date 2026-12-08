"""The layering of `tea/`, read off the tree, and each import held to it.

A layer is a package in `tea/`, as `tea/core/`. Its facade, `tea/core/core.py`,
re-exports what is named of it from outside: names, and some of its modules
whole (`from . import fixtures as fixtures`). An edge is a module of a layer
named for another, as `tea/host/core.py`: the only module of the host that
imports the core, and only the core's facade or a module that facade exports.
No edges make a cycle. A layer names nothing of what a program is written with,
`tea/tea.py`, which names the layers' facades, as does everything outside
`tea/`.

Run from `python/` to print the layering, each layer and what it may name:
`uv run python layering.py`.
"""

import ast
from collections.abc import Iterator, Mapping
from pathlib import Path

type Sources = Mapping[Path, str]
"""Each module's path, from `python/`, and its text."""

type Dotted = tuple[str, ...]


def read(root: Path) -> Sources:
    """The modules of `tea/` and those beside it, under `root`."""
    paths = [*(root / "tea").rglob("*.py"), *root.glob("*.py")]
    return {path.relative_to(root): path.read_text() for path in paths}


def layers(sources: Sources) -> list[str]:
    return sorted(
        {p.parts[1] for p in sources if p.parts[0] == "tea" and len(p.parts) > 2}
    )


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


def exported(layer: str, sources: Sources) -> set[str]:
    """The modules of `layer` it names from outside: its facade, and each module
    its facade exports whole.
    """
    facade = ast.parse(sources[Path("tea", layer, f"{layer}.py")])
    return {layer} | {
        alias.name
        for node in facade.body
        if isinstance(node, ast.ImportFrom) and node.level == 1 and node.module is None
        for alias in node.names
    }


def edges(sources: Sources) -> dict[str, list[str]]:
    """Each layer, and those it may name: one for each edge module it has."""
    names = layers(sources)
    return {
        upper: sorted(
            p.stem
            for p in sources
            if p.parent == Path("tea", upper) and p.stem in names and p.stem != upper
        )
        for upper in names
    }


def listing(sources: Sources) -> str:
    """The layering, a line for each universe: its path, and what it may name."""
    packages = {("tea",), *(("tea", layer) for layer in layers(sources))}
    public = sorted(
        {
            m[1]
            for p in sources
            if p.parent == Path("tea")
            for _, m in imported(p, sources[p], packages)
            if m[0] == "tea" and m[1] in layers(sources)
        }
    )
    lines = [
        ("tea", public),
        *((f"tea/{upper}", lower) for upper, lower in edges(sources).items()),
    ]
    return "".join(
        f"{path}:{''.join(f' tea/{name}' for name in names)}\n" for path, names in lines
    )


def violations(sources: Sources) -> list[str]:
    """Each import against the layering, and each cycle of edges."""
    names = layers(sources)
    packages = {("tea",), *(("tea", layer) for layer in names)}
    doors = {layer: exported(layer, sources) for layer in names}
    found: list[str] = []
    for path, text in sorted(sources.items()):
        for line, module in imported(path, text, packages):
            if (why := against(path, module, doors)) is not None:
                found.append(f"{path}:{line}: names {'.'.join(module)}, {why}")
    return found + cycles(edges(sources))


def against(path: Path, module: Dotted, doors: Mapping[str, set[str]]) -> str | None:
    """Why `path` may not import `module`, if it may not: `doors` are each
    layer's modules named from outside it.
    """
    owner = path.parts[1] if path.parts[0] == "tea" and len(path.parts) > 2 else None
    if module[0] != "tea" or module[1:2] == (owner,):
        return None
    elif module[1:2] == () or module[1] not in doors:
        return None if owner is None else "above every layer"
    elif owner is not None and path.stem != module[1]:
        return f"outside its edge, tea/{owner}/{module[1]}.py"
    elif module[2:3] == () or module[2] not in doors[module[1]]:
        return f"past the facade of tea/{module[1]}"
    else:
        return None


def cycles(edges: Mapping[str, list[str]]) -> list[str]:
    """Each edge that closes a cycle."""
    found: list[str] = []

    def reach(layer: str, path: tuple[str, ...]) -> None:
        for lower in edges[layer]:
            if lower in path:
                cycle = " ".join((*path, lower))
                found.append(f"tea/{layer}/{lower}.py: closes the cycle {cycle}")
            else:
                reach(lower, (*path, lower))

    for layer in edges:
        reach(layer, (layer,))
    return found


def main() -> None:
    print(listing(read(Path(__file__).parent)), end="")


if __name__ == "__main__":
    main()
