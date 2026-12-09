"""Write, into DEST, what the type checker needs to hold the layering: a pyright config and a gated typeshed.

One map drives both: each layer's source root, the layers it declares, and, for
a binding, the one standard-library module it may import. A prototype of what a
typing-helpers package would generate from each distribution's metadata.
"""

import json
import re
import shutil
import sys
from pathlib import Path

import basedpyright

PKGS = Path(__file__).parent / "pkgs"
REAL_PLATFORMS = ("Linux", "Darwin", "Windows")

# layer -> (declared layers, the standard-library module it binds)
STRICT: dict[str, tuple[tuple[str, ...], str | None]] = {
    "bindings-time": ((), "time"),
    "bindings-os": ((), "os"),
    "a": (("bindings-time",), None),
    "c": (("a",), None),
}
UNRESTRICTED: dict[str, tuple[str, ...]] = {"root": ("bindings-time", "bindings-os")}
# Withheld from every strict layer though nothing here binds them.
ALSO_WITHHELD = ("json",)


def src(layer: str) -> str:
    return str(PKGS / layer / "src")


def platform(binds: str | None) -> str:
    """The made-up platform a layer is checked under: one for strict layers, one per binding."""
    return f"bkzbindings-{binds}" if binds else "bkzstrict"


def gate_typeshed(dest: Path) -> None:
    """Copy typeshed, limiting each withheld module to the real platforms and its binding's."""
    bundled = next(Path(basedpyright.__file__).parent.rglob("typeshed-fallback"))
    shutil.copytree(bundled, dest, dirs_exist_ok=True)
    allowed = {module: [] for module in ALSO_WITHHELD}
    for _, binds in STRICT.values():
        if binds:
            allowed.setdefault(binds, []).append(platform(binds))
    versions = dest / "stdlib" / "VERSIONS"
    text = versions.read_text()
    for module, bindings in allowed.items():
        platforms = ",".join((*REAL_PLATFORMS, *bindings))
        text, count = re.subn(
            rf"^{re.escape(module)}: (\S+)$", rf"{module}: \1;platforms={platforms}", text, flags=re.MULTILINE
        )
        assert count == 1, module
    versions.write_text(text)


def config(typeshed: Path) -> dict[str, object]:
    environments: list[dict[str, object]] = []
    for layer, (declares, binds) in STRICT.items():
        environments.append({
            "root": src(layer),
            "extraPaths": [src(other) for other in declares],
            "pythonPlatform": platform(binds),
        })
    for layer, declares in UNRESTRICTED.items():
        environments.append({"root": src(layer), "extraPaths": [src(other) for other in declares]})
    return {
        "typeCheckingMode": "all",
        "reportUnusedCallResult": "none",
        "typeshedPath": str(typeshed),
        "pythonPlatform": "Linux",  # unset, unrestricted code loses the gated modules too
        "include": [str(PKGS)],
        "executionEnvironments": environments,
    }


def main(dest: Path) -> None:
    gate_typeshed(dest / "typeshed")
    (dest / "pyrightconfig.json").write_text(json.dumps(config(dest / "typeshed"), indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
