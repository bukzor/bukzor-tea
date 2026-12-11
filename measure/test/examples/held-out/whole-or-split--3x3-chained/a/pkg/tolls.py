def base(axles: int) -> int:
    if axles > 4:
        return 12
    elif axles > 2:
        return 8
    else:
        return 4


def adjusted(price: int, hour: int) -> int:
    if hour < 6:
        return price // 2
    elif hour >= 17:
        return price * 2
    else:
        return price


def toll(axles: int, hour: int) -> int:
    return adjusted(base(axles), hour)
