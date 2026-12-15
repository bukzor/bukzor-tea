"""What a run sees of the record: its view, which the driver copies for the run to work on."""

from __future__ import annotations

from collections.abc import Mapping

from record import lint, tree
from record.tree import File, Files


def is_run_record(name: str) -> bool:
    return lint.run_role(name.rsplit("/", 1)[-1]) is not None


def view(files: Files, directory: str, prefix: str) -> Files:
    """What a run on `directory` sees of the tree whose files are `files`, run records left out.

    A run on a `q=` directory (propose) sees that directory; a run on an `a=` directory (work,
    compose, accept, a check's rerun) sees it and the `question.yaml` beside it. Every run
    sees the tree's `CLAUDE.md`, and the `a=` directory of each answer that a record it sees
    names as a given (`prefix` is the tree's path from the repository's root, as such a given
    names it).
    """

    def under(d: str) -> dict[str, File]:
        return {n: f for n, f in files.items() if n.startswith(d + "/") and not is_run_record(n)}

    seen = {n: files[n] for n in ["CLAUDE.md"] if n in files} | under(directory)
    if tree.kind_of(directory.rsplit("/", 1)[-1]) == "a":
        beside = f"{directory.rsplit('/', 1)[0]}/question.yaml"
        seen |= {beside: files[beside]} if beside in files else {}
    lent: set[str] = set()
    while more := {a for a in given_answers(seen, prefix) if a not in lent}:
        lent |= more
        for answer in more:
            seen |= under(answer)
    return seen


def givens(files: Files) -> list[Mapping[str, object]]:
    """Every given that the question and answer records among `files` name."""
    found: list[Mapping[str, object]] = []
    for name, file in sorted(files.items()):
        if name.rsplit("/", 1)[-1] not in ("question.yaml", "answer.yaml"):
            continue
        try:
            record = tree.parse(name, file.data)
        except ValueError:
            continue
        items = record.get("givens") if isinstance(record, Mapping) else None
        found += [g for g in items if isinstance(g, Mapping)] if isinstance(items, list) else []
    return found


def given_answers(files: Files, prefix: str) -> set[str]:
    """The `a=` directories, from the tree's root, of the answers given in `files`."""
    named = (g.get("answer") for g in givens(files))
    lead = prefix + "/" if prefix else ""
    return {a.removeprefix(lead) for a in named if isinstance(a, str) and a.startswith(lead)}


def given_files(files: Files) -> list[tuple[str, str]]:
    """The `(path, commit)` of each file given in `files`."""
    pairs = ((g.get("path"), g.get("commit")) for g in givens(files))
    return [(p, c) for p, c in pairs if isinstance(p, str) and isinstance(c, str)]
