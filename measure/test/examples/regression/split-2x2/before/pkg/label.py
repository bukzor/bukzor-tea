def label(size: int, color: str) -> str:
    if size > 10:
        big = "big"
    else:
        big = "small"
    if color == "r":
        hue = "red"
    else:
        hue = "blue"
    return f"{big} {hue}"
