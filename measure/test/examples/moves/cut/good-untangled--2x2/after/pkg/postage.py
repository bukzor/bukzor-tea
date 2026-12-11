def rate(weight: int) -> int:
    if weight > 500:
        return 7
    else:
        return 4


def fee(days: int) -> int:
    if days <= 1:
        return 9
    else:
        return 0


def postage(weight: int, days: int) -> int:
    return rate(weight) + fee(days)
