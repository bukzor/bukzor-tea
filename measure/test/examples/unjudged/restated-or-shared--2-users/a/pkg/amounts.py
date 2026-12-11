def at_least_zero(amount: int) -> int:
    return amount if amount > 0 else 0


def refund(paid: int, price: int) -> int:
    return at_least_zero(paid - price)


def shortfall(stock: int, ordered: int) -> int:
    return at_least_zero(ordered - stock)
