def postage(weight: int, days: int) -> int:
    if weight > 2000:
        rate = 12
    elif weight > 500:
        rate = 7
    else:
        rate = 4
    if days <= 1:
        fee = 9
    elif days <= 3:
        fee = 5
    else:
        fee = 0
    return rate + fee
