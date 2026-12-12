def tier(visits: int) -> int:
    if visits > 12:
        return 30
    else:
        return 18


def joining(months: int) -> int:
    if months <= 1:
        return 15
    else:
        return 0


def dues(visits: int, months: int) -> int:
    return tier(visits) + joining(months)
