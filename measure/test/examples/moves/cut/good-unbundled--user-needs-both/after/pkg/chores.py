def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> tuple[float, str]:
    return celsius(fahrenheit), shout(text)
