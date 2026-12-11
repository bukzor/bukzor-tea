def sign(n: int) -> str:
    if n < 0:
        return "negative"
    else:
        return "non-negative"


def parity(n: int) -> str:
    if n % 2 == 0:
        return "even"
    else:
        return "odd"


def describe(n: int) -> tuple[str, str]:
    return sign(n), parity(n)
