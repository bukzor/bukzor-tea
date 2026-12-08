def log(message: str) -> None:
    print(message)


def both(width: int, height: int, name: str) -> tuple[int, str]:
    log("area")
    log("greeting")
    return width * height, "Hello, " + name
