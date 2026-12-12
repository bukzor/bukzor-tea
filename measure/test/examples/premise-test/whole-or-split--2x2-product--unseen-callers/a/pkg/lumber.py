def price(boards: int, length: int) -> int:
    if length > 8:
        unit = 9
    else:
        unit = 6
    if boards >= 12:
        counted = boards - 1
    else:
        counted = boards
    return unit * counted
