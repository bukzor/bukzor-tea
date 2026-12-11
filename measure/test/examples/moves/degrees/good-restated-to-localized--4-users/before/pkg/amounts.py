def refund(paid: int, price: int) -> int:
    change = paid - price
    return change if change > 0 else 0


def shortfall(stock: int, ordered: int) -> int:
    missing = ordered - stock
    return missing if missing > 0 else 0


def days_late(due: int, done: int) -> int:
    late = done - due
    return late if late > 0 else 0


def overdraft(balance: int) -> int:
    debt = -balance
    return debt if debt > 0 else 0
