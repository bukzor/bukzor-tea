"""The git the record needs, and only reading: the tree at `HEAD`, ignore rules, objects, history."""

from __future__ import annotations

import subprocess
from collections.abc import Collection, Mapping, Sequence
from pathlib import Path
from typing import Literal, TypedDict, cast

type BlobMode = Literal["100644", "100755", "120000"]
BLOB_MODES: Sequence[BlobMode] = ("100644", "100755", "120000")


class Change(TypedDict):
    commit: str
    status: str
    path: Path


def git(repo: Path, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args], input=stdin, capture_output=True, text=True, check=False
    )


def toplevel(path: Path) -> Path | None:
    """The root of the git work tree containing `path`, if any."""
    done = git(path, "rev-parse", "--show-toplevel")
    return Path(done.stdout.strip()) if done.returncode == 0 else None


def committed_files(root: Path) -> Mapping[str, tuple[BlobMode, bytes]]:
    """Each file beneath `root` as committed at `HEAD`, by its path from `root`: its mode and
    content. None if `HEAD` has no `root`; a submodule is not a file. Raises if `root` is in no
    repository with a commit."""
    prefix = git(root, "rev-parse", "--show-prefix")
    assert prefix.returncode == 0, ("not in a git work tree", root, prefix.stderr)
    listing = git(root, "ls-tree", "-r", "-z", "--full-tree", f"HEAD:{prefix.stdout.strip()}")
    if listing.returncode != 0:
        head = git(root, "rev-parse", "--verify", "--quiet", "HEAD")
        assert head.returncode == 0, ("no commit at HEAD", root)
        return {}
    entries: list[tuple[BlobMode, str, str]] = []
    for line in listing.stdout.split("\0"):
        if not line:
            continue
        meta, name = line.split("\t", 1)
        mode, kind, oid = meta.split()
        if kind == "blob" and mode in BLOB_MODES:
            entries.append((cast(BlobMode, mode), oid, name))
    blobs = read_blobs(root, [oid for _, oid, _ in entries])
    return {name: (mode, blobs[oid]) for mode, oid, name in entries}


def read_blobs(repo: Path, oids: Sequence[str]) -> Mapping[str, bytes]:
    """The content of each blob named, by its id."""
    done = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        input="".join(oid + "\n" for oid in oids).encode(),
        capture_output=True,
        check=True,
    )
    out, at, blobs = done.stdout, 0, dict[str, bytes]()
    for _ in oids:
        end = out.index(b"\n", at)
        oid, _kind, size = out[at:end].decode().split()
        blobs[oid] = out[end + 1 : end + 1 + int(size)]
        at = end + 1 + int(size) + 1
    return blobs


def ignored(root: Path, names: Collection[str]) -> frozenset[str]:
    """Those of `names` (paths beneath `root`) that the repository's ignore rules match."""
    if not names:
        return frozenset()
    done = git(root, "check-ignore", "--no-index", "-z", "--stdin", stdin="\0".join(names) + "\0")
    assert done.returncode in (0, 1), done.stderr
    return frozenset(name for name in done.stdout.split("\0") if name)


def object_exists(repo: Path, commit: str, path: str) -> bool:
    return git(repo, "cat-file", "-e", f"{commit}:{path}").returncode == 0


def changes(root: Path, pathspec: str) -> Sequence[Change]:
    """Each change other than an addition that a commit made to a path beneath `root` matching
    `pathspec`, newest first: modified (M), deleted (D) or changed in type (T). A rename is
    a deletion and an addition."""
    done = git(
        root,
        "log",
        "--diff-filter=MDT",
        "--no-renames",
        "--format=commit %H",
        "--name-status",
        "--relative",
        "--",
        pathspec,
    )
    assert done.returncode == 0, done.stderr
    found: list[Change] = []
    current = ""
    for line in done.stdout.splitlines():
        if line.startswith("commit "):
            current = line.removeprefix("commit ")
        elif line:
            status, name = line.split("\t", 1)
            found.append({"commit": current, "status": status, "path": root / name})
    return found
