def log(message: str) -> None:
    print(message)


def load(line: str) -> str:
    return line.split(",")[0]


def greet(name: str) -> str:
    log("loading")
    log("greeting")
    return "Hello, " + name
