def label(size: int, color: str, shape: str) -> str:
    if size > 10:
        big = "big"
    else:
        big = "small"
    if color == "r":
        hue = "red"
    else:
        hue = "blue"
    if shape == "o":
        form = "round"
    else:
        form = "square"
    return f"{big} {hue} {form}"
