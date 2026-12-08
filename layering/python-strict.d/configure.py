"""Write, into DEST, what the type checker needs to hold the layering: a pyright config and a gated typeshed.

One map drives both: each layer's source root, the layers it declares, and, for
a wrapper, the one standard-library module it may import. A prototype of what a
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

# layer -> (declared layers, the standard-library module it wraps)
STRICT: dict[str, tuple[tuple[str, ...], str | None]] = {
    "stdlib-time": ((), "time"),
    "stdlib-os": ((), "os"),
    "a": (("stdlib-time",), None),
    "c": (("a",), None),
}
UNRESTRICTED: dict[str, tuple[str, ...]] = {"root": ("stdlib-time", "stdlib-os")}
# Withheld from every strict layer though nothing here wraps them.
ALSO_WITHHELD = ("json",)


def src(layer: str) -> str:
    return str(PKGS / layer / "src")


def gate_typeshed(dest: Path) -> None:
    """Copy typeshed, limiting each withheld module to the real platforms and its wrapper's."""
    bundled = next(Path(basedpyright.__file__).parent.rglob("typeshed-fallback"))
    shutil.copytree(bundled, dest, dirs_exist_ok=True)
    allowed = {module: [] for module in ALSO_WITHHELD}
    for layer, (_, wraps) in STRICT.items():
        if wraps:
            allowed.setdefault(wraps, []).append(f"bkzstrict-{layer}")
    versions = dest / "stdlib" / "VERSIONS"
    text = versions.read_text()
    for module, wrappers in allowed.items():
        platforms = ",".join((*REAL_PLATFORMS, *wrappers))
        text, count = re.subn(
            rf"^{re.escape(module)}: (\S+)$", rf"{module}: \1;platforms={platforms}", text, flags=re.MULTILINE
        )
        assert count == 1, module
    versions.write_text(text)


def config(typeshed: Path) -> dict[str, object]:
    environments: list[dict[str, object]] = []
    for layer, (declares, wraps) in STRICT.items():
        environments.append({
            "root": src(layer),
            "extraPaths": [src(other) for other in declares],
            "pythonPlatform": f"bkzstrict-{layer}" if wraps else "bkzstrict",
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
