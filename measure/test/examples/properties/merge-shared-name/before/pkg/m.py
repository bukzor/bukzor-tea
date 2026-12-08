def log(message: str) -> None:
    print(message)


def area(width: int, height: int) -> int:
    log("area")
    return width * height


def greeting(name: str) -> str:
    log("greeting")
    return "Hello, " + name
