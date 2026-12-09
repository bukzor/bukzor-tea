VAT_RATE = 0.2


def gross(net: float) -> float:
    return net * (1 + VAT_RATE)


def vat(net: float) -> float:
    return net * VAT_RATE


def net_of(gross: float) -> float:
    return gross / (1 + VAT_RATE)
