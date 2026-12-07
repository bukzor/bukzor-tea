from scorer.columns import Row
from scorer.compare import Change, compare, heaviest


def _rows(**scores: int) -> list[Row]:
    return [Row(name, {}, score) for name, score in scores.items()]


class DescribeHeaviest:
    def it_takes_the_highest_score(self) -> None:
        assert heaviest(_rows(a=1, b=3, c=2)) == Row("b", {}, 3)

    def it_breaks_a_tie_by_qualname(self) -> None:
        assert heaviest(_rows(b=3, a=3)) == Row("a", {}, 3)

    def it_is_none_for_no_parts(self) -> None:
        assert heaviest([]) is None


class DescribeCompare:
    def it_lists_only_the_parts_that_changed(self) -> None:
        result = compare(_rows(a=1, b=2, c=3), _rows(a=1, b=5, d=4))
        assert set(result.changes) == {
            Change("b", 2, 5),
            Change("c", 3, None),
            Change("d", None, 4),
        }

    def it_orders_the_changes_largest_first(self) -> None:
        result = compare(_rows(a=1, b=9), _rows(a=2, b=1))
        assert [c.qualname for c in result.changes] == ["b", "a"]

    def it_gives_each_change_its_delta(self) -> None:
        assert [c.delta for c in (Change("a", 2, 5), Change("b", 3, None))] == [3, -3]

    def it_sums_a_qualname_defined_twice(self) -> None:
        old = [Row("a", {}, 1), Row("a", {}, 2)]
        assert compare(old, _rows(a=3)).changes == ()

    def it_totals_each_side(self) -> None:
        result = compare(_rows(a=1, b=2), _rows(a=4))
        assert (result.old_total, result.new_total) == (3, 4)


class DescribeTheFlag:
    """Score moved between parts while the heaviest part did not get lighter."""

    def it_flags_a_shift_that_leaves_the_heaviest_as_heavy(self) -> None:
        assert compare(_rows(a=9, b=2, c=3), _rows(a=9, b=1, c=4)).shifted

    def it_counts_an_added_part_as_rising(self) -> None:
        assert compare(_rows(a=9, b=4), _rows(a=9, b=2, c=2)).shifted

    def it_counts_a_removed_part_as_falling(self) -> None:
        assert compare(_rows(a=9, b=2, c=2), _rows(a=9, b=4)).shifted

    def it_does_not_flag_when_the_heaviest_got_lighter(self) -> None:
        assert not compare(_rows(a=9, b=2), _rows(a=5, b=6)).shifted

    def it_does_not_flag_when_nothing_fell(self) -> None:
        assert not compare(_rows(a=9, b=2), _rows(a=9, b=3)).shifted

    def it_does_not_flag_when_nothing_rose(self) -> None:
        assert not compare(_rows(a=9, b=2), _rows(a=9, b=1)).shifted
