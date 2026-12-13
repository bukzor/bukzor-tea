#!/usr/bin/env python3
"""Check that each answer of explainer.kb/ still rests on what it cites.

Run from the repository's root. Fails where a cited file is gone, or a
cited claim is removed or struck from its ledger. Then lists, for each
answer, how many commits have touched what it cites since the last commit
to explainer.kb/: each such commit says the whole of it was checked.
"""

import re
import subprocess
import sys
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path

ROOT = Path("explainer.kb")
# A claim's line in a ledger of Skill(llm-claims), as `recertify` reads it.
CLAIM = re.compile(
    r"^\s*[*-]\s+(~~)?([A-Z][A-Z0-9_]*)[?!+]*(?:~~)?[?!+]*(?:\s+\([^)]*\))*\s*(?::|<-)",
    re.MULTILINE,
)


@dataclass(frozen=True)
class Entry:
    path: Path
    cites: Sequence[str]


def frontmatter(text: str) -> Sequence[str] | None:
    """The lines between a leading pair of `---`, or None where there is none."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None
    else:
        return lines[1 : lines.index("---", 1)]


def parsed(path: Path, lines: Sequence[str]) -> Entry:
    """The one field the check needs, read without a YAML parser: a block
    list `cites:`."""
    start = lines.index("cites:")
    cites: list[str] = []
    for line in lines[start + 1 :]:
        if not line.startswith("  - "):
            break
        cites.append(line.removeprefix("  - ").strip())
    assert cites, path
    return Entry(path, cites)


def claims(ledger: str) -> tuple[frozenset[str], frozenset[str]]:
    """The labels a ledger's text defines, and those of them it strikes."""
    found = [
        (bool(match.group(1)), str(match.group(2))) for match in CLAIM.finditer(ledger)
    ]
    return (
        frozenset(label for _, label in found),
        frozenset(label for struck, label in found if struck),
    )


def cited_path(cite: str) -> Path:
    return Path(cite.split("#", 1)[0])


HELD_OUT = Path("measure/held-out")


def faults(entry: Entry, read: dict[Path, str | None]) -> Iterator[str]:
    """What is wrong with one entry's cites, given each cited file's text
    (None where the file is gone; "" for a directory)."""
    for cite in entry.cites:
        path = cited_path(cite)
        if path.is_relative_to(HELD_OUT):
            yield f"{entry.path}: {path} is held out, and is never cited"
            continue
        text = read[path]
        if text is None:
            yield f"{entry.path}: {path} is gone"
        elif "#" in cite:
            label = cite.split("#", 1)[1]
            defined, struck = claims(text)
            if label not in defined:
                yield f"{entry.path}: {path} holds no claim {label}"
            elif label in struck:
                yield f"{entry.path}: {path} strikes {label}"


def load_entries() -> Sequence[Entry]:
    entries: list[Entry] = []
    for path in sorted(ROOT.rglob("*.md")):
        lines = frontmatter(path.read_text())
        if lines is not None:
            entries.append(parsed(path, lines))
    return entries


def load_cited(entries: Sequence[Entry]) -> dict[Path, str | None]:
    read: dict[Path, str | None] = {}
    for path in {cited_path(cite) for entry in entries for cite in entry.cites}:
        if path.is_dir() or path.is_relative_to(HELD_OUT):
            read[path] = ""
        else:
            read[path] = path.read_text() if path.is_file() else None
    return read


def run_git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=False)


def last_checked() -> str:
    """The last commit to the explainer, which says all of it was checked."""
    log = run_git("log", "-1", "--format=%h", "--", str(ROOT))
    assert log.returncode == 0 and log.stdout.strip(), log.stderr
    return log.stdout.strip()


def count_since(entry: Entry, checked_at: str) -> int:
    """How many commits touched what the entry cites since it was checked."""
    paths = sorted({str(cited_path(cite)) for cite in entry.cites})
    log = run_git("log", "--oneline", f"{checked_at}..HEAD", "--", *paths)
    assert log.returncode == 0, log.stderr
    return len(log.stdout.splitlines())


def main() -> int:
    entries = load_entries()
    assert entries, ROOT
    read = load_cited(entries)
    found = [fault for entry in entries for fault in faults(entry, read)]
    for fault in found:
        print("FAULT", fault)
    if not found:
        checked_at = last_checked()
        for entry in entries:
            since = count_since(entry, checked_at)
            if since:
                print(f"{since:3} commits since {checked_at}: {entry.path}")
    print(f"{len(entries)} entries, {len(found)} faults")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
