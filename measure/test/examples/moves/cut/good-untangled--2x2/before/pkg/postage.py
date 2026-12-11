def postage(weight: int, days: int) -> int:
    if weight > 500:
        rate = 7
    else:
        rate = 4
    if days <= 1:
        fee = 9
    else:
        fee = 0
    return rate + fee
