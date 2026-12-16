"""Git that reads none of the owner's configuration, and leaves nothing in their store.

[!DRAFT] agent-authored 2026-12-16, unit 027 of the trust plan, vetoable.

The owner's `init.templatedir` installs hooks that move every new repository's `.git` into
`~/.local/state/git-localhost-store/repos/`, one entry per path, and an entry outlives its
repository. Thousands of scratch repositories a day filled the disk's metadata, and a reused
scratch path gets its old repository back. So every site of measure2 that makes a repository
(`git init`, `git clone`) runs with `ENV`: the global config is `isolated.gitconfig` (an
identity, the default branch, no signing, no template), and there is no system config. A site
that reads the owner's repositories (`record.git`) does not use it. A repository made with it
holds no hooks, so a test that wants one makes `.git/hooks` first.
"""

from __future__ import annotations

import os
import re
from collections.abc import Collection, Mapping
from pathlib import Path

CONFIG = Path(__file__).with_name("isolated.gitconfig")
ENV: Mapping[str, str] = {"GIT_CONFIG_GLOBAL": str(CONFIG), "GIT_CONFIG_NOSYSTEM": "1"}
STORE = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state") / (
    "git-localhost-store/repos"
)
# A store entry is named for its repository's path, non-alphanumerics as `-`.
# `mkdtemp`'s eight characters, `_` included, as the name has them.
SUITE = re.compile(r"-measure2-suite-[a-z0-9-]{8}-")


# What `cases` and `ratchet drive` keep at the repository's root: a `cases` invocation's
# directory, named for the time, and a driven run's transcripts.
INVOCATION = re.compile(r"\d{4}-\d\d-\d\dT\d{6}")


def kept_in_trash(trash: Path) -> frozenset[str]:
    """The invocation directories of `cases` and the runs' transcript directories in `trash`."""
    transcripts = trash / "boxed-transcripts"
    found = [p.name for p in trash.glob("*") if INVOCATION.fullmatch(p.name)]
    found += [f"boxed-transcripts/{p.name}" for p in transcripts.glob("*")]
    return frozenset(found)


def environ(extra: Mapping[str, str] | None = None) -> dict[str, str]:
    """This process's environment, isolated, and `extra` over it."""
    return {**os.environ, **ENV, **(extra or {})}


def entries() -> frozenset[str] | None:
    """The names in the owner's store, or None where there is no store to grow."""
    return frozenset(p.name for p in STORE.iterdir()) if STORE.is_dir() else None


def added(before: Collection[str] | None, own: str | None = None) -> list[str]:
    """The store entries made since `before` (from `entries`), sorted: none where there is no
    store. A test session other than the one whose private temporary directory is `own` may be
    running beside this one: its entries (`SUITE`) are not this one's."""
    after = entries()
    if before is None or after is None:
        return []
    mine = re.sub(r"[^A-Za-z0-9]", "-", own) if own else None
    return sorted(
        name for name in after - set(before) if not SUITE.search(name) or (mine and mine in name)
    )
