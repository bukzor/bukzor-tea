"""Hold one tree of kids' finance to its layering, read from each distribution's pyproject.toml.

`configure TREE DEST` writes a basedpyright config and a gated typeshed into DEST:
each layer, and each layer's tests, sees only the distributions it declares (its
`dependencies`, or its `test` dependency group plus itself), and strict code is
refused a few effectful standard-library modules.

`test TREE` runs each layer's tests with nothing on the path but the layer and
what it reaches: nothing above it is present.
"""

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
    test = tuple(dep for dep in groups.get("test", ()) if dep not in THIRD_PARTY)
    return Layer(data["project"]["name"], pyproject.parent, tuple(data["project"]["dependencies"]), test)


def read_tree(tree: Path) -> dict[str, Layer]:
    layers = (read_layer(path) for path in sorted(tree.glob("*/pyproject.toml")))
    return {layer.name: layer for layer in layers}


def src(layers: Mapping[str, Layer], name: str) -> str:
    return str(layers[name].dir / "src")


def environments(layers: Mapping[str, Layer]) -> list[dict[str, object]]:
    envs: list[dict[str, object]] = []
    for layer in layers.values():
        platform = {"pythonPlatform": "bkzstrict"} if layer.strict else {}
        envs.append({"root": src(layers, layer.name), "extraPaths": [src(layers, d) for d in layer.declares]} | platform)
        if (layer.dir / "tests").is_dir():
            sees = (layer.name, *layer.test_declares)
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


def main(argv: Sequence[str]) -> int:
    match argv:
        case ["configure", tree, dest]:
            write_config(Path(tree).resolve(), Path(dest).resolve())
            return 0
        case ["test", tree]:
            return run_tests(Path(tree).resolve())
        case _:
            raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
