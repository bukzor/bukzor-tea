def describe(n: int) -> tuple[str, str]:
    if n < 0:
        sign = "negative"
    else:
        sign = "non-negative"
    if n % 2 == 0:
        parity = "even"
    else:
        parity = "odd"
    return sign, parity
