from scorer.calibrate import judge, measures, tally
from scorer.columns import Row
from scorer.pairs import Pair, Side


def _pair(simpler: Side) -> Pair:
    return Pair("p", "a" * 40, "b" * 40, "x", simpler, "w", "r", "open", "n")


def _row(name: str, score: int, paths: int) -> Row:
    return Row(name, {"paths": paths}, score)


class DescribeMeasures:
    def it_sums_each_column_and_the_score_and_takes_the_heaviest(self) -> None:
        rows = [_row("a", 5, 1), _row("b", 3, 2)]
        assert measures(rows) == {"paths": 3, "score": 8, "heaviest": 5}

    def it_is_zero_for_no_parts(self) -> None:
        assert measures([]) == {"score": 0, "heaviest": 0}


class DescribeJudge:
    def it_is_right_where_the_simpler_side_measures_less(self) -> None:
        before = [_row("a", 9, 4)]
        after = [_row("a", 4, 2), _row("b", 4, 3)]
        judgment = judge(_pair("after"), before, after)
        assert judgment.right == {"paths": False, "score": True, "heaviest": True}

    def it_reads_the_owners_direction_from_the_pair(self) -> None:
        before = [_row("a", 1, 1)]
        after = [_row("a", 2, 1)]
        assert judge(_pair("before"), before, after).right["score"]
        assert not judge(_pair("after"), before, after).right["score"]

    def it_counts_a_tie_as_wrong(self) -> None:
        rows = [_row("a", 1, 1)]
        assert not any(judge(_pair("after"), rows, rows).right.values())


class DescribeTally:
    def it_counts_the_pairs_each_measure_ranks_rightly(self) -> None:
        low, high = [_row("a", 1, 2)], [_row("a", 2, 1)]
        judgments = [
            judge(_pair("after"), high, low),
            judge(_pair("after"), low, high),
        ]
        assert tally(judgments) == {"paths": 1, "score": 1, "heaviest": 1}
