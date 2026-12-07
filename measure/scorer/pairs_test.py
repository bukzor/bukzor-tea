import re
import subprocess
from pathlib import Path

from scorer.pairs import PAIRS_FILE, SIDES, STATUSES, Pair, load_pairs

SHA = re.compile(r"[0-9a-f]{40}")


def has_path(revision: str, path: str) -> bool:
    found = subprocess.run(
        ["git", "cat-file", "-e", f"{revision}:{path}"],
        cwd=Path(__file__).parent,
        capture_output=True,
        check=False,
    )
    return found.returncode == 0


class DescribeRealPairs:
    def it_has_pairs_with_distinct_ids(self) -> None:
        pairs = load_pairs()
        assert pairs, PAIRS_FILE
        assert len({p.id for p in pairs}) == len(pairs)

    def it_names_full_shas_and_known_values(self) -> None:
        for p in load_pairs():
            assert SHA.fullmatch(p.before), p
            assert SHA.fullmatch(p.after), p
            assert p.before != p.after, p
            assert p.simpler in SIDES, p
            assert p.status in STATUSES, p
            assert p.words and p.recorded_in, p

    def it_has_the_package_at_both_revisions(self) -> None:
        for p in load_pairs():
            assert has_path(p.before, p.path), (p.id, p.before)
            assert has_path(p.after, p.path), (p.id, p.after)


class DescribePair:
    def it_names_the_simpler_revision(self) -> None:
        p = Pair("x", "a" * 40, "b" * 40, "p", "after", "w", "r", "open", "n")
        assert (p.simpler_revision, p.other_revision) == ("b" * 40, "a" * 40)
