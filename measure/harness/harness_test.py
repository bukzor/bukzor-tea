"""Run: `uv run --with pytest pytest -q measure/harness/harness_test.py`."""

from harness import strip_form_tests

SOURCE = '''\
"""Tests of spec.md, through side a's API."""
from pkg.kiln import firing

import pytest


def test_R1_low_load_path():
    assert firing(40) == 310


@pytest.mark.skip
def test_differ_steps():
    from pkg.kiln import heat
    assert heat(40) == 240


def test_R2_high_load_path():
    assert firing(41) == 410
'''

EXPECTED = """\
from pkg.kiln import firing

import pytest


def test_R1_low_load_path():
    assert firing(40) == 310


def test_R2_high_load_path():
    assert firing(41) == 410
"""


def test_strip_form_tests_drops_the_docstring_and_differ_tests_with_decorators():
    assert strip_form_tests(SOURCE) == EXPECTED
