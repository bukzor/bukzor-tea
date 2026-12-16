"""Every launch test keeps what it records (the held-back record, transcripts) in its own
temporary directory, never in the session's or the real one."""

from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def records(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("BOXED_TRANSCRIPTS", str(tmp_path / "transcripts"))
    return tmp_path / "transcripts"
