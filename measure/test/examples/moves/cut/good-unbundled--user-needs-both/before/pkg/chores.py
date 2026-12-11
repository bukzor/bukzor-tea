def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> tuple[float, str]:
    return prepare(fahrenheit, text)
