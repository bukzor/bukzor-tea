def total(amounts: list[int]) -> int:
    result = 0
    for amount in amounts:
        result += amount
    return result


def largest(amounts: list[int]) -> int | None:
    best = None
    for amount in amounts:
        if best is None or amount > best:
            best = amount
    return best


def joined(names: list[str]) -> str:
    text = ""
    for i, name in enumerate(names):
        if i:
            text += ", "
        text += name
    return text
