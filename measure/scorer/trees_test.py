from pathlib import Path

from scorer.trees import is_test_code, read_directory, read_tree


def _write(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        _ = (root / name).write_text(text)


class DescribeReadDirectory:
    def it_reads_the_modules_by_relative_path_without_test_code(
        self, tmp_path: Path
    ) -> None:
        _write(
            tmp_path / "pkg",
            {
                "a.py": "A = 1",
                "sub/b.py": "B = 1",
                "a_test.py": "",
                "fixtures.py": "",
                "notes.md": "N",
            },
        )
        assert read_directory(tmp_path / "pkg") == (
            "pkg",
            {"a.py": "A = 1", "sub/b.py": "B = 1"},
        )


class DescribeIsTestCode:
    def it_takes_tests_and_test_support_by_name(self) -> None:
        sources = {
            "a.py": "",
            "a_test.py": "",
            "test_b.py": "",
            "testing.py": "",
            "fixtures.py": "",
            "sub/conftest.py": "",
        }
        assert is_test_code("pkg", sources) == set(sources) - {"a.py"}

    def it_takes_a_module_that_imports_test_code(self) -> None:
        sources = {
            "a.py": "from .b import x",
            "b.py": "",
            "refused.py": "from pkg.a_test import y",
            "uses.py": "from . import refused",
            "sub/__init__.py": "from .. import testing",
            "a_test.py": "from .a import x",
            "testing.py": "from .b import x",
        }
        assert is_test_code("pkg", sources) == {
            "a_test.py",
            "testing.py",
            "refused.py",
            "uses.py",
            "sub/__init__.py",
        }

    def it_keeps_a_module_only_tests_import(self) -> None:
        sources = {"trace.py": "", "trace_test.py": "from .trace import t"}
        assert is_test_code("pkg", sources) == {"trace_test.py"}


class DescribeReadTree:
    def it_reads_a_revision_of_a_tracked_directory(self) -> None:
        here = Path(__file__).parent
        package, sources = read_tree(f"HEAD:{here.parent.name}/{here.name}", here)
        assert package == "scorer"
        assert "parts.py" in sources and "parts_test.py" not in sources, sorted(sources)
