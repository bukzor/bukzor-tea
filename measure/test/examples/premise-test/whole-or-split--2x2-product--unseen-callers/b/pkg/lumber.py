def unit(length: int) -> int:
    if length > 8:
        return 9
    else:
        return 6


def counted(boards: int) -> int:
    if boards >= 12:
        return boards - 1
    else:
        return boards


def price(boards: int, length: int) -> int:
    return unit(length) * counted(boards)
