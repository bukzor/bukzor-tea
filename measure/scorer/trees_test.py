from pathlib import Path

from scorer.trees import read_directory, read_tree


def _write(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        _ = (root / name).write_text(text)


class DescribeReadDirectory:
    def it_reads_the_modules_by_relative_path_without_tests(
        self, tmp_path: Path
    ) -> None:
        _write(
            tmp_path / "pkg",
            {"a.py": "A", "sub/b.py": "B", "a_test.py": "T", "notes.md": "N"},
        )
        assert read_directory(tmp_path / "pkg") == (
            "pkg",
            {"a.py": "A", "sub/b.py": "B"},
        )


class DescribeReadTree:
    def it_reads_a_revision_of_a_tracked_directory(self) -> None:
        here = Path(__file__).parent
        package, sources = read_tree(f"HEAD:{here.parent.name}/{here.name}", here)
        assert package == "scorer"
        assert "parts.py" in sources and "parts_test.py" not in sources, sorted(sources)
