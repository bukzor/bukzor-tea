def portion(millilitres: int, name: str) -> tuple[int, str]:
    return (millilitres + 249) // 250, name.title() + ":"


def card(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{caption} {amount} cups"


def shelf(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{amount}c | {caption}"


def menu(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{caption} ({amount} cups)"
