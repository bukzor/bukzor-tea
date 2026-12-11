def share(amount: int, parts: int) -> int:
    return amount // parts


def deposit(price: int) -> int:
    return share(price, 2)


def tip(bill: int) -> int:
    return share(bill, 10)
