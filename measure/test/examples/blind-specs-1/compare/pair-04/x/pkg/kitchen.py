def cups(millilitres: int) -> int:
    return (millilitres + 249) // 250


def heading(name: str) -> str:
    return name.title() + ":"


def card(millilitres: int, name: str) -> str:
    return f"{heading(name)} {cups(millilitres)} cups"


def shelf(millilitres: int, name: str) -> str:
    return f"{cups(millilitres)}c | {heading(name)}"


def menu(millilitres: int, name: str) -> str:
    return f"{heading(name)} ({cups(millilitres)} cups)"
