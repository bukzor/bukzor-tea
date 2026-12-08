def log(message: str) -> None:
    print(message)


def load(line: str) -> str:
    log("loading")
    return line.split(",")[0]


def greet(name: str) -> str:
    log("greeting")
    return "Hello, " + name
