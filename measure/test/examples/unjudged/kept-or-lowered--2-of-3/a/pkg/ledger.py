def balance(credits: int, debits: int, floor: bool) -> int:
    amount = credits - debits
    if floor and amount < 0:
        amount = 0
    return amount


def spendable(credits: int, debits: int) -> int:
    return balance(credits, debits, floor=True)


def statement(credits: int, debits: int) -> str:
    return f"balance: {balance(credits, debits, floor=True)}"


def audit(credits: int, debits: int) -> str:
    return f"net: {balance(credits, debits, floor=False)}"
