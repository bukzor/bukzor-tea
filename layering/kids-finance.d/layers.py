"""Hold one tree of kids' finance to its layering, read from each distribution's pyproject.toml.

`configure TREE DEST` writes a basedpyright config and a gated typeshed into DEST:
each layer sees only the distributions it declares (its `dependencies`), its tests
see the layer and what it declares plus their `tests` dependency group (TEST_INHERITS),
and strict code is refused a few effectful standard-library modules.

`test TREE` runs each layer's tests with nothing on the path but the layer and
what it reaches: none of its dependents is present.
"""

import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

REAL_PLATFORMS = ("Linux", "Darwin", "Windows")
WITHHELD = ("os", "time", "random", "socket", "subprocess", "json")
THIRD_PARTY = ("pytest",)  # resolved from the checker's own environment


@dataclass(frozen=True)
class Layer:
    name: str
    dir: Path
    declares: tuple[str, ...]
    test_declares: tuple[str, ...]

    @property
    def strict(self) -> bool:
        return self.name.startswith(("bkz-strict-", "bkz-bindings-"))


def read_layer(pyproject: Path) -> Layer:
    data = tomllib.loads(pyproject.read_text())
    groups: Mapping[str, Sequence[str]] = data.get("dependency-groups", {})
    tests = tuple(dep for dep in groups.get("tests", ()) if dep not in THIRD_PARTY)
    return Layer(data["project"]["name"], pyproject.parent, tuple(data["project"]["dependencies"]), tests)


def read_tree(tree: Path) -> dict[str, Layer]:
    layers = (read_layer(path) for path in sorted(tree.glob("*/pyproject.toml")))
    return {layer.name: layer for layer in layers}


def src(layers: Mapping[str, Layer], name: str) -> str:
    return str(layers[name].dir / "src")


def environments(layers: Mapping[str, Layer]) -> list[Mapping[str, object]]:
    envs: list[Mapping[str, object]] = []
    for layer in layers.values():
        platform = {"pythonPlatform": "bkzstrict"} if layer.strict else {}
        envs.append({"root": src(layers, layer.name), "extraPaths": [src(layers, d) for d in layer.declares]} | platform)
        if (layer.dir / "tests").is_dir():
            sees = (layer.name, *layer.declares, *layer.test_declares)
            envs.append({"root": str(layer.dir / "tests"), "extraPaths": [src(layers, d) for d in sees]} | platform)
    return envs


def pyright_config(layers: Mapping[str, Layer], tree: Path, typeshed: Path) -> dict[str, object]:
    return {
        "typeCheckingMode": "all",
        "reportUnusedCallResult": "none",
        "reportImplicitOverride": "none",
        "typeshedPath": str(typeshed),
        "pythonPlatform": "Linux",
        "include": [str(tree)],
        "executionEnvironments": environments(layers),
    }


def gated_versions(text: str) -> str:
    """typeshed's VERSIONS, with each withheld module limited to the real platforms."""
    for module in WITHHELD:
        text, count = re.subn(
            rf"^{module}: (\S+)$", rf"{module}: \1;platforms={','.join(REAL_PLATFORMS)}", text, flags=re.MULTILINE
        )
        assert count == 1, module
    return text


def write_config(tree: Path, dest: Path) -> None:
    import basedpyright

    bundled = next(Path(basedpyright.__file__).parent.rglob("typeshed-fallback"))
    shutil.copytree(bundled, dest / "typeshed", dirs_exist_ok=True)
    versions = dest / "typeshed" / "stdlib" / "VERSIONS"
    versions.write_text(gated_versions(versions.read_text()))
    config = pyright_config(read_tree(tree), tree, dest / "typeshed")
    (dest / "pyrightconfig.json").write_text(json.dumps(config, indent=2))


def reach(layers: Mapping[str, Layer], names: Sequence[str]) -> list[str]:
    """The names, and every layer they reach, transitively: what must be present at run time."""
    seen: list[str] = []
    todo = list(names)
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.append(name)
            todo.extend(layers[name].declares)
    return seen


def run_tests(tree: Path) -> int:
    layers = read_tree(tree)
    failed = 0
    for layer in layers.values():
        if not (layer.dir / "tests").is_dir():
            continue
        path = os.pathsep.join(src(layers, name) for name in reach(layers, (layer.name, *layer.test_declares)))
        env = os.environ | {"PYTHONPATH": path, "PYTHONDONTWRITEBYTECODE": "1"}
        command = [sys.executable, "-P", "-m", "pytest", "-q", "-p", "no:cacheprovider", "--import-mode=importlib"]
        result = subprocess.run([*command, str(layer.dir / "tests")], env=env, capture_output=True, text=True)
        print(f"{layer.name}: {result.stdout.strip().splitlines()[-1]}")
        failed += result.returncode != 0
    return failed


def tree_files(tree: Path) -> dict[str, list[str]]:
    paths = (p for p in tree.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    return {str(p.relative_to(tree)): p.read_text().splitlines() for p in paths}


def diff_counts(old: Path, new: Path) -> list[tuple[str, str, int, int]]:
    """Per layer and part (src, tests, pyproject.toml): lines removed and added from OLD to NEW."""
    before, after = tree_files(old), tree_files(new)
    counts: dict[tuple[str, str], list[int]] = {}
    for path in sorted(before.keys() | after.keys()):
        changed = [
            line[0]
            for line in difflib.unified_diff(before.get(path, []), after.get(path, []), n=0, lineterm="")
            if line[:1] in "+-" and line[:3] not in ("+++", "---")
        ]
        if changed:
            layer, part = (path.split("/") + [""])[:2]
            count = counts.setdefault((layer, part), [0, 0])
            count[0] += changed.count("-")
            count[1] += changed.count("+")
    return [(layer, part, removed, added) for (layer, part), (removed, added) in sorted(counts.items())]


def format_counts(old: Path, new: Path) -> str:
    rows = diff_counts(old, new)
    lines = [f"{layer:18} {part:15} -{removed:<4} +{added}" for layer, part, removed, added in rows]
    touched = {layer for layer, part, *_ in rows if part == "src"}
    untouched = sorted({layer.dir.name for layer in read_tree(old).values()} - touched)
    total = f"total: -{sum(r[2] for r in rows)} +{sum(r[3] for r in rows)}; source untouched: {' '.join(untouched)}"
    return "\n".join([*lines, total])


def main(argv: Sequence[str]) -> int:
    match argv:
        case ["diff", old, new]:
            print(format_counts(Path(old), Path(new)))
            return 0
        case ["configure", tree, dest]:
            write_config(Path(tree).resolve(), Path(dest).resolve())
            return 0
        case ["test", tree]:
            return run_tests(Path(tree).resolve())
        case _:
            raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
