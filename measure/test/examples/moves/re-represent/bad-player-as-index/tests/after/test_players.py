import pytest

from pkg.players import home_rank, name, other, pawn_direction

WHITE, BLACK = 0, 1


def test_r1_other_is_the_opponent():
    assert other(WHITE) == BLACK
    assert other(BLACK) == WHITE


def test_r2_pawns_move_up_for_white_and_down_for_black():
    assert pawn_direction(WHITE) == 1
    assert pawn_direction(BLACK) == -1


def test_r3_home_ranks():
    assert home_rank(WHITE) == 0
    assert home_rank(BLACK) == 7


def test_r4_names():
    assert name(WHITE) == "White"
    assert name(BLACK) == "Black"


@pytest.mark.parametrize("function", [other, pawn_direction, home_rank, name])
@pytest.mark.parametrize("player", [2, -1, 99])
def test_differs_any_other_value_is_an_assertion_error(function, player: int):
    with pytest.raises(AssertionError):
        function(player)
