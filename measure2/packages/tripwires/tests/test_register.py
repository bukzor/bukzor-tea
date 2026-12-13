from pathlib import Path

import pytest
from tripwires.register import load_register, run_row

ROW = {"simplification": "s", "underserves": "u", "upgrade": "up"}


def test_a_row_fires_when_its_command_exits_nonzero(tmp_path: Path):
    assert run_row({**ROW, "outgrown-when": "false"}, tmp_path)["fired"] is True
    assert run_row({**ROW, "outgrown-when": "true"}, tmp_path)["fired"] is False


def test_a_row_runs_beside_its_register(tmp_path: Path):
    (tmp_path / "marker").touch()
    assert run_row({**ROW, "outgrown-when": "test -e marker"}, tmp_path)["fired"] is False


def test_a_row_missing_a_field_is_refused(tmp_path: Path):
    register = tmp_path / "tripwires.yaml"
    register.write_text("- {simplification: s, outgrown-when: 'true'}\n")
    with pytest.raises(AssertionError):
        load_register(register)
