def half(amount: int) -> int:
    return amount // 2


def tenth(amount: int) -> int:
    return amount // 10


def deposit(price: int) -> int:
    return half(price)


def tip(bill: int) -> int:
    return tenth(bill)
