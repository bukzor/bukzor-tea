def rate(guests: int) -> int:
    if guests > 2:
        return 200
    else:
        return 120


def billed(nights: int) -> int:
    if nights >= 7:
        return nights - 1
    else:
        return nights


def cost(nights: int, guests: int) -> int:
    return rate(guests) * billed(nights)
