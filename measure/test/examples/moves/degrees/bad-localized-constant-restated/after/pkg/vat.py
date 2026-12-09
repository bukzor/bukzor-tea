def gross(net: float) -> float:
    return net * (1 + 0.2)


def vat(net: float) -> float:
    return net * 0.2


def net_of(gross: float) -> float:
    return gross / (1 + 0.2)
