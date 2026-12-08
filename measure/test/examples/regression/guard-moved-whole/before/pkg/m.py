class EmptyName(ValueError):
    pass


def load(line: str) -> tuple[str, int]:
    name, age = line.split(",")
    if not name:
        raise EmptyName(name)
    if not age.isdigit():
        raise ValueError(line)
    return name, int(age)


def greet(name: str) -> str:
    return "Hello, " + name
