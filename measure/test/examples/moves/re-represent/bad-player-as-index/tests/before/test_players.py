from pkg.players import home_rank, name, other, pawn_direction


def test_r1_other_is_the_opponent():
    assert other("white") == "black"
    assert other("black") == "white"


def test_r2_pawns_move_up_for_white_and_down_for_black():
    assert pawn_direction("white") == 1
    assert pawn_direction("black") == -1


def test_r3_home_ranks():
    assert home_rank("white") == 0
    assert home_rank("black") == 7


def test_r4_names():
    assert name("white") == "White"
    assert name("black") == "Black"


def test_differs_an_unknown_string_is_taken_for_black():
    assert other("green") == "white"  # type: ignore[arg-type]
    assert pawn_direction("green") == -1  # type: ignore[arg-type]
    assert home_rank("green") == 7  # type: ignore[arg-type]
    assert name("green") == "Green"
