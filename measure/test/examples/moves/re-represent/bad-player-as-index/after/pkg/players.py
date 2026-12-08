type Player = int  # 0 is white, 1 is black

NAMES = ("White", "Black")


def other(player: Player) -> Player:
    assert player in (0, 1), player
    return 1 - player


def pawn_direction(player: Player) -> int:
    assert player in (0, 1), player
    return 1 - 2 * player


def home_rank(player: Player) -> int:
    assert player in (0, 1), player
    return 7 * player


def name(player: Player) -> str:
    assert player in (0, 1), player
    return NAMES[player]
