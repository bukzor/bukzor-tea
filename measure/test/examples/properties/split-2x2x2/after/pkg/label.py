def bigness(size: int) -> str:
    if size > 10:
        return "big"
    else:
        return "small"


def hue(color: str) -> str:
    if color == "r":
        return "red"
    else:
        return "blue"


def form(shape: str) -> str:
    if shape == "o":
        return "round"
    else:
        return "square"


def label(big: str, hue: str, form: str) -> str:
    return f"{big} {hue} {form}"
