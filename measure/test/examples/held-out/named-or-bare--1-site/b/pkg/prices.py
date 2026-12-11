VAT_RATE = 0.2


def tax(net: float) -> float:
    return net * VAT_RATE
