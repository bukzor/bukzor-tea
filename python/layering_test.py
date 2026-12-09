from pathlib import Path

import pytest

import layering
from layering import LAYERING

HERE = Path(__file__).parent


class DescribeTheLayering:
    def it_holds_of_the_tree(self):
        assert layering.violations(layering.read(HERE), LAYERING) == []

    @pytest.mark.parametrize(
        ("path", "line"),
        [
            pytest.param("tea/core/run.py", "from ..host.host import Host", id="up"),
            pytest.param(
                "tea/host/pump.py", "from ..record.record import Monitor", id="tests'"
            ),
            pytest.param("tea/core/run.py", "from .fixtures import Tick", id="testing"),
            pytest.param(
                "tea/host/pump.py", "from ..core.run import Run", id="facadeless"
            ),
            pytest.param(
                "tea/record/wire.py", "from ..tea import Machine", id="public"
            ),
            pytest.param(
                "ask.py", "from tea.core.machine import Machine", id="outside"
            ),
            pytest.param(
                "ask.py", "from tea.core.run_test import Keeping", id="a test"
            ),
            pytest.param(
                "traces_test.py", "from tea.core.core import Machine", id="inside"
            ),
            pytest.param(
                "tea/hosting.py",
                "from .record.record import Monitor",
                id="a facade's group",
            ),
            pytest.param("tea/core/x/y.py", "", id="undeclared"),
            pytest.param(
                "tea/core/machine.py", "from .run import Run", id="a module cycle"
            ),
        ],
    )
    def it_refuses_an_import_against_it(self, path: str, line: str):
        sources = {**layering.read(HERE)}
        sources[Path(path)] = f"{sources.get(Path(path), '')}{line}\n"

        assert [v for v in layering.violations(sources, LAYERING) if v.startswith(path)]

    @pytest.mark.parametrize(
        ("group", "lowers", "why"),
        [
            pytest.param(
                "tea/derived", ("tea/core", "tea/record"), "none", id="unused"
            ),
            pytest.param("tea/core", ("tea/host",), "cycle", id="cycle"),
            pytest.param(
                "tea/core[tests]",
                ("tea/core", "tea/core[testing]", "tea/derived"),
                "dependent",
                id="a dependent",
            ),
        ],
    )
    def it_refuses_a_declaration_against_the_tree(
        self, group: str, lowers: tuple[str, ...], why: str
    ):
        declared = {**LAYERING, group: lowers}

        found = layering.violations(layering.read(HERE), declared)

        assert [v for v in found if v.startswith(f"{group}:") and why in v]
