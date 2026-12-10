"""recertify [LEDGER.md ...]

Rerun the tests that certify a claim ledger's claims, and report each claim's
standing. The ledger `X.md` is certified by the pytest project beside it,
`X.certification.d/`; its test `test_<label>` or `test_<label>__<detail>`
certifies the claim LABEL. A test whose label is retracted, or names no claim,
fails the run.

With no arguments, every ledger in the repository that has such a project.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree

from recertify.ledger import claims, verdicts

PROJECT = ".certification.d"


def find_ledgers(root: Path) -> list[Path]:
    listed = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "ls-files",
            "--cached",
            "--others",
            "--exclude-standard",
            f"*{PROJECT}/pyproject.toml",
        ],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.split()
    projects = sorted({root / Path(path).parent for path in listed})
    return [ledger for ledger in map(ledger_of, projects) if ledger.is_file()]


def ledger_of(project: Path) -> Path:
    return project.with_name(project.name.removesuffix(PROJECT) + ".md")


def find_root() -> Path:
    found = subprocess.run(
        ["git", "-C", str(Path(__file__).parent), "rev-parse", "--show-toplevel"],
        check=True,
        capture_output=True,
        text=True,
    )
    return Path(found.stdout.strip())


def run_tests(project: Path) -> tuple[int, str, dict[str, bool]]:
    """Run the project's tests: the exit status, the output, and whether
    each test passed."""
    with tempfile.TemporaryDirectory() as scratch:
        report = Path(scratch) / "junit.xml"
        done = subprocess.run(
            [
                "uv",
                "run",
                "--quiet",
                "pytest",
                "-q",
                "-p",
                "no:cacheprovider",
                f"--junitxml={report}",
            ],
            cwd=project,
            capture_output=True,
            text=True,
            check=False,  # a failing test is a result, reported per claim
        )
        cases: list[ElementTree.Element] = (
            list(ElementTree.parse(report).iter("testcase")) if report.exists() else []
        )
        outcomes = {case.get("name", ""): len(case) == 0 for case in cases}
    return done.returncode, done.stdout + done.stderr, outcomes


def recertify(ledger: Path) -> bool:
    project = ledger.with_name(ledger.stem + PROJECT)
    assert ledger.suffix == ".md" and (project / "pyproject.toml").is_file(), ledger
    found = claims(ledger.read_text())
    status, output, outcomes = run_tests(project)
    rows = verdicts(found, outcomes)
    for verdict, label, test in rows:
        print(f"{verdict:9}  {label:24}  {test}")
    certified = {label for verdict, label, _ in rows if verdict == "PASS"}
    print(
        f"{os.path.relpath(ledger)}: {len(certified)} of {len(found.live)} claims certified"
    )
    ok = status == 0 and all(verdict == "PASS" for verdict, _, _ in rows)
    if not ok:
        print(output)
    return ok


def main() -> None:
    arguments = sys.argv[1:]
    if {"-h", "--help"} & set(arguments):
        print(__doc__)
        return
    ledgers = [Path(path) for path in arguments] or find_ledgers(find_root())
    results = [recertify(ledger) for ledger in ledgers]
    sys.exit(0 if all(results) else 1)
