"""Measure `python/` for `python-tea.md`: each module's imports by layer, the
names its edge modules and public interface hand on, and the `isinstance`
tests and ambient state in what ships.

Run as `measure.py PYTHON_DIR SECTION`, SECTION one of: imports, stdlib,
reexports, fixtures, isinstance, ambient, lines.
"""

import ast
import sys
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

PRELUDE = {"typing", "dataclasses", "enum", "collections.abc"}
"""The prelude of the Python lowering (`python-claims.md`, PURE_EACH)."""

SUPPORT = {"fixtures", "testing"}


def modules(root: Path) -> list[Path]:
    return sorted(
        p.relative_to(root) for p in [*(root / "tea").rglob("*.py"), *root.glob("*.py")]
    )


def layer_names(paths: list[Path]) -> set[str]:
    return {p.parts[1] for p in paths if p.parts[0] == "tea" and len(p.parts) > 2}


def layer(path: Path) -> str:
    """`tea/core`, `tea` for `tea/tea.py` and `tea/browser.py`, `.` outside."""
    if path.parts[0] != "tea":
        return "."
    return "/".join(path.parts[:2]) if len(path.parts) > 2 else "tea"


def role(path: Path, layers: set[str]) -> str:
    """What the module is: tests, support, facade, edge, or shipped."""
    stem = path.stem
    if stem.endswith("_test") or stem.startswith("test_"):
        return "tests"
    if stem in SUPPORT:
        return "support"
    if path.parts[0] == "tea" and len(path.parts) > 2:
        if stem == path.parts[1]:
            return "facade"
        if stem in layers:
            return "edge"
    return "shipped"


def imports(root: Path, path: Path) -> Iterator[tuple[int, str, list[str]]]:
    """Each module `path` imports, dotted, with its line and the names taken."""
    package = list(path.parent.parts) if path.parts[0] == "tea" else []
    for node in ast.walk(ast.parse((root / path).read_text())):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name, []
        elif isinstance(node, ast.ImportFrom):
            base = package[: len(package) - node.level + 1] if node.level else []
            module = [*base, *(node.module.split(".") if node.module else [])]
            names = [a.name for a in node.names]
            if (root / Path(*module)).is_dir():
                for name in names:
                    yield node.lineno, ".".join([*module, name]), []
            else:
                yield node.lineno, ".".join(module), names


def target(module: str, path: Path, layers: set[str]) -> str:
    """What an import names: a layer (through an edge module, the layer the
    edge is for), a standard-library module, or a third-party one.
    """
    parts = module.split(".")
    if parts[0] == "tea":
        if len(parts) > 1 and parts[1] in layers:
            if (
                len(parts) > 2
                and parts[2] in layers
                and parts[2] != parts[1]
                and parts[1] == (path.parts[1] if len(path.parts) > 2 else "")
            ):
                return f"tea/{parts[2]} (edge)"
            return f"tea/{parts[1]}"
        return "tea"
    if module in PRELUDE or parts[0] in PRELUDE:
        return f"prelude:{module}"
    top = "collections.abc" if module.startswith("collections.abc") else parts[0]
    if top in sys.stdlib_module_names:
        return f"stdlib:{module}"
    return f"local:{module}" if top in local_names else f"third-party:{module}"


local_names: set[str] = set()


def section_imports(root: Path) -> None:
    """Each module, its layer and role, and what it names, one line each."""
    paths = modules(root)
    layers = layer_names(paths)
    for path in paths:
        named = sorted(
            {
                t
                for _, m, _ in imports(root, path)
                if (t := target(m, path, layers)) != layer(path)
                and not t.startswith("prelude:")
            }
        )
        print(f"{path}\t{layer(path)}\t{role(path, layers)}\t{' '.join(named)}")


def section_stdlib(root: Path) -> None:
    """Each standard-library module outside the prelude, and who imports it,
    by layer and role.
    """
    paths = modules(root)
    layers = layer_names(paths)
    users: dict[str, set[str]] = defaultdict(set)
    for path in paths:
        for _, m, _ in imports(root, path):
            if (t := target(m, path, layers)).startswith("stdlib:"):
                users[t.removeprefix("stdlib:")].add(
                    f"{layer(path)}:{role(path, layers)}:{path.name}"
                )
    for module in sorted(users):
        print(f"{module}\t{' '.join(sorted(users[module]))}")


def section_reexports(root: Path) -> None:
    """For each edge module, facade and `tea/tea.py`: how many names it hands
    on, by the layer and module that define them.
    """
    paths = modules(root)
    layers = layer_names(paths)
    for path in paths:
        if role(path, layers) not in {"edge", "facade"} and path != Path("tea/tea.py"):
            continue
        counts: dict[str, int] = defaultdict(int)
        for _, m, names in imports(root, path):
            parts = m.split(".")
            where = "/".join(parts[:2]) if parts[0] == "tea" else m
            home = parts[-1] if parts[-1] not in layers or len(parts) > 2 else ""
            counts[f"{where}:{home}"] += max(len(names), 1)
        print(
            f"{path}\t{role(path, layers)}\t"
            + " ".join(f"{k}={v}" for k, v in sorted(counts.items()))
        )


def section_fixtures(root: Path) -> None:
    """Each import of test support (`fixtures`, `testing`) by a module that is
    neither a test nor test support.
    """
    paths = modules(root)
    layers = layer_names(paths)
    for path in paths:
        if role(path, layers) in {"tests", "support"}:
            continue
        for line, m, names in imports(root, path):
            if m.split(".")[-1] in SUPPORT:
                print(f"{path}:{line}\t{m}\t{' '.join(names)}")


def section_isinstance(root: Path) -> None:
    """Each `isinstance` and `issubclass` in `tea/` outside tests and support,
    with the class it tests against, as written.
    """
    paths = modules(root)
    layers = layer_names(paths)
    for path in paths:
        if path.parts[0] != "tea" or role(path, layers) in {"tests", "support"}:
            continue
        calls = [
            node
            for node in ast.walk(ast.parse((root / path).read_text()))
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in {"isinstance", "issubclass"}
        ]
        for node in sorted(calls, key=lambda n: n.lineno):
            assert isinstance(node.func, ast.Name)
            cls = ast.unparse(node.args[1])
            print(f"{path}:{node.lineno}\t{node.func.id}\t{cls}")


def section_ambient(root: Path) -> None:
    """State that outlives a call, in `tea/` outside tests: each `ContextVar`
    and `functools` cache, and each method but `__init__` that assigns to an
    attribute of `self`.
    """
    paths = modules(root)
    layers = layer_names(paths)
    for path in paths:
        if path.parts[0] != "tea" or role(path, layers) == "tests":
            continue
        tree = ast.parse((root / path).read_text())
        found: set[tuple[int, str]] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id in {"ContextVar", "cache"}:
                found.add((node.lineno, node.id))
            if isinstance(node, ast.FunctionDef) and node.name != "__init__":
                for sub in ast.walk(node):
                    if (
                        isinstance(sub, ast.Attribute)
                        and isinstance(sub.ctx, ast.Store)
                        and isinstance(sub.value, ast.Name)
                        and sub.value.id == "self"
                    ):
                        found.add((sub.lineno, f"self.{sub.attr} = in {node.name}"))
        for line, what in sorted(found):
            print(f"{path}:{line}\t{what}")


def section_lines(root: Path) -> None:
    """Lines per module, for pricing a change."""
    for path in modules(root):
        print(f"{path}\t{len((root / path).read_text().splitlines())}")


def main() -> None:
    root, section = Path(sys.argv[1]), sys.argv[2]
    local_names.update(p.stem for p in root.glob("*.py"))
    globals()[f"section_{section}"](root)


if __name__ == "__main__":
    main()
