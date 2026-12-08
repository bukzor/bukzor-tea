from typing import Literal

type Player = Literal["white", "black"]


def other(player: Player) -> Player:
    return "black" if player == "white" else "white"


def pawn_direction(player: Player) -> int:
    return 1 if player == "white" else -1


def home_rank(player: Player) -> int:
    return 0 if player == "white" else 7


def name(player: Player) -> str:
    return player.capitalize()
