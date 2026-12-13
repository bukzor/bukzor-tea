from pkg.tally import joined, largest, total


def test_r1_total_sums():
    assert total([1, 2, 3]) == 6
    assert total([-5, 5, 7]) == 7
    assert total([4]) == 4


def test_r1_total_of_nothing_is_zero():
    assert total([]) == 0


def test_r2_largest_is_the_greatest():
    assert largest([3, 9, 2]) == 9
    assert largest([9, 3, 2]) == 9
    assert largest([2, 3, 9]) == 9
    assert largest([5, 5]) == 5


def test_r2_largest_works_below_zero():
    assert largest([-3, -1, -2]) == -1
    assert largest([0]) == 0
    assert largest([-1, 0]) == 0


def test_r2_largest_of_nothing_is_none():
    assert largest([]) is None


def test_r3_joined_separates_with_comma_and_space():
    assert joined(["a", "b", "c"]) == "a, b, c"
    assert joined(["a", "b"]) == "a, b"
    assert joined(["only"]) == "only"
    assert joined(["", ""]) == ", "


def test_r3_joined_of_nothing_is_empty():
    assert joined([]) == ""
