"""A run record, written: the one record ratchet writes, by `ratchet drive` or by hand."""

from __future__ import annotations

from collections.abc import Collection, Mapping
from pathlib import Path

import yaml

from . import schemas
from .tree import Json


def write_run_record(
    directory: Path,
    record: Mapping[str, Json],
    path: Path | None = None,
    taken: Collection[str] = (),
) -> Path:
    """Write `record` at `path`, or as the next `run.ROLE.N.yaml` in `directory` that neither
    exists nor is in `taken`; it must validate."""
    errors = [e.message for e in schemas.validator("run").iter_errors(record)]
    assert not errors, (directory, errors)
    if path is None:
        role = record["role"]
        n = 1
        while (name := f"run.{role}.{n}.yaml") in taken or (directory / name).exists():
            n += 1
        path = directory / name
    _ = path.write_text(yaml.safe_dump(dict(record), sort_keys=False))
    return path
