def cost(nights: int, guests: int) -> int:
    if guests > 2:
        rate = 200
    else:
        rate = 120
    if nights >= 7:
        billed = nights - 1
    else:
        billed = nights
    return rate * billed
