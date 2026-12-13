def toll(axles: int, hour: int) -> int:
    if axles > 4:
        price = 12
    elif axles > 2:
        price = 8
    else:
        price = 4
    if hour < 6:
        price = price // 2
    elif hour >= 17:
        price = price * 2
    return price
