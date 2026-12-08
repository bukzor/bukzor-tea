from pathlib import Path

import pytest

import layering

HERE = Path(__file__).parent

LAYERING = """\
tea: tea/core tea/derived tea/record
tea/core:
tea/derived: tea/core
tea/host: tea/core tea/record
tea/record: tea/core
"""


class DescribeTheLayering:
    def it_is_what_the_tree_declares(self):
        assert layering.listing(layering.read(HERE)) == LAYERING

    def it_holds_of_every_import(self):
        assert layering.violations(layering.read(HERE)) == []

    @pytest.mark.parametrize(
        ("path", "line"),
        [
            pytest.param("tea/core/run.py", "from ..host.host import Host", id="up"),
            pytest.param(
                "tea/host/pump.py", "from ..core.core import Run", id="edgeless"
            ),
            pytest.param(
                "tea/host/core.py", "from ..core.run import Run", id="facadeless"
            ),
            pytest.param(
                "tea/record/wire.py", "from ..tea import Machine", id="public"
            ),
            pytest.param(
                "ask.py", "from tea.core.machine import Machine", id="outside"
            ),
            pytest.param(
                "tea/core/host.py", "from ..host.host import Host", id="cycle"
            ),
        ],
    )
    def it_refuses_an_import_against_it(self, path: str, line: str):
        sources = {**layering.read(HERE)}
        sources[Path(path)] = f"{sources.get(Path(path), '')}{line}\n"

        assert [v for v in layering.violations(sources) if v.startswith(path)]
