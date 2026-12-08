class EmptyName(ValueError):
    pass


def load(line: str) -> tuple[str, int]:
    name, age = line.split(",")
    if not age.isdigit():
        raise ValueError(line)
    return name, int(age)


def greet(name: str) -> str:
    if not name:
        raise EmptyName(name)
    return "Hello, " + name
