import json

import pytest

from pkg.export import Row, export, to_csv, to_json

ROWS = [Row("tea", 3), Row("cake", 12)]


def test_r1_csv_is_one_line_per_row():
    assert export(ROWS, "csv") == "tea,3\ncake,12"
    assert export(ROWS[:1], "csv") == "tea,3"


def test_r1_csv_of_nothing_is_empty():
    assert export([], "csv") == ""


def test_r2_json_is_a_list_of_dicts():
    assert export(ROWS, "json") == json.dumps([{"name": "tea", "amount": 3}, {"name": "cake", "amount": 12}])


def test_r2_json_of_nothing_is_an_empty_list():
    assert export([], "json") == "[]"


def test_r3_each_format_has_its_function():
    assert to_csv(ROWS) == export(ROWS, "csv")
    assert to_json(ROWS) == export(ROWS, "json")


def test_differs_an_unknown_format_raises_key_error():
    with pytest.raises(KeyError):
        export(ROWS, "xml")  # type: ignore[arg-type]
