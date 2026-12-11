def balance(credits: int, debits: int) -> int:
    return credits - debits


def spendable(credits: int, debits: int) -> int:
    amount = balance(credits, debits)
    if amount < 0:
        amount = 0
    return amount


def statement(credits: int, debits: int) -> str:
    amount = balance(credits, debits)
    if amount < 0:
        amount = 0
    return f"balance: {amount}"


def audit(credits: int, debits: int) -> str:
    return f"net: {balance(credits, debits)}"
