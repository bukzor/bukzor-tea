def refund(paid: int, price: int) -> int:
    change = paid - price
    return change if change > 0 else 0


def shortfall(stock: int, ordered: int) -> int:
    missing = ordered - stock
    return missing if missing > 0 else 0
