"""Records what each case here is expected to give, from the reference tools.

A case is a directory holding a `pyproject.toml` and one package, its only
subdirectory. Beside them this writes, never by hand:

- `diagnostics.json`: what the basedpyright CLI at the pin
  (`measure/pyright/version`) reports, run in the case's directory, reduced to
  what a comparison needs: the file (relative to the package's root), the
  range (counting from 0), the rule and the severity.
- `rows.json`: the Python scorer's rows (`scorer.score`) for the package read
  as `scorer.trees.read_directory` reads it, test code excluded, each with the
  qualnames its part names (`scorer.parts`), which a row counts but does not
  hold; or the error the scorer raised.

Each is a JSON list, an element per line, so a change is reviewed as a diff.

    uv run python test/examples/record.py [CASE...]   # from measure/; all by default
"""

import json
import shutil
import subprocess
import sys
from collections.abc import Iterable, Sequence
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent
MEASURE = EXAMPLES.parent.parent


def main(argv: Sequence[str]) -> None:
    sys.path.insert(0, str(MEASURE))
    cli = _pinned_cli()
    for case in [Path(arg).resolve() for arg in argv] or cases():
        _write(case / "diagnostics.json", diagnostics(cli, case))
        _write(case / "rows.json", rows(case))
        print(case.relative_to(EXAMPLES))


def cases() -> list[Path]:
    """Every case, in order of path."""
    return sorted(config.parent for config in EXAMPLES.rglob("pyproject.toml"))


def package_of(case: Path) -> Path:
    """The case's package: its only subdirectory."""
    (package,) = (child for child in case.iterdir() if child.is_dir())
    return package


def diagnostics(cli: str, case: Path) -> list[object]:
    run = subprocess.run(
        [cli, "--outputjson"], cwd=case, capture_output=True, text=True
    )
    if run.returncode not in (0, 1):  # 1: it reported an error
        sys.exit(f"{case}: basedpyright exited {run.returncode}\n{run.stderr}")
    report = json.loads(run.stdout)
    root = package_of(case)
    found = [
        {
            "path": Path(d["file"]).relative_to(root).as_posix(),
            "range": d["range"],
            "rule": d.get("rule"),
            "severity": d["severity"],
        }
        for d in report["generalDiagnostics"]
    ]
    return sorted(found, key=json.dumps)


def rows(case: Path) -> list[object]:
    from scorer.columns import row
    from scorer.parts import parts
    from scorer.trees import read_directory

    package, sources = read_directory(package_of(case))
    try:  # as `scorer.score.score`, keeping each part's names
        scored = [(part, row(part)) for part in parts(package, sources)]
    except Exception as error:  # a refutation too: recorded, not raised
        return [{"error": f"{type(error).__name__}: {error}"}]
    return [
        {
            "qualname": r.qualname,
            "score": r.score,
            "columns": dict(r.columns),
            "names": sorted(part.names),
        }
        for part, r in scored
    ]


def _pinned_cli() -> str:
    cli = shutil.which("basedpyright")
    if cli is None:
        sys.exit("no basedpyright on PATH: run under `uv run`, from measure/")
    pin = (MEASURE / "pyright/version").read_text().strip()
    version = subprocess.run(
        [cli, "--version"], capture_output=True, text=True, check=True
    ).stdout
    if not version.startswith(f"basedpyright {pin}\n"):
        sys.exit(f"basedpyright is not at the pin {pin}: {version}")
    return cli


def _write(path: Path, items: Iterable[object]) -> None:
    lines = [json.dumps(item, ensure_ascii=False) for item in items]
    path.write_text("[\n" + ",\n".join(lines) + "\n]\n" if lines else "[]\n")


if __name__ == "__main__":
    main(sys.argv[1:])
