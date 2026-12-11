def toll(axles: int, hour: int) -> int:
    if axles > 2:
        price = 8
    else:
        price = 4
    if hour < 6:
        price = price // 2
    return price
