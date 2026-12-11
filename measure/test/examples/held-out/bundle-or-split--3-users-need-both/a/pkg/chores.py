def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> str:
    return f"{shout(text)} {celsius(fahrenheit):.0f}C"


def ticker(fahrenheit: float, text: str) -> str:
    return f"{celsius(fahrenheit):.1f}C | {shout(text)}"


def headline(fahrenheit: float, text: str) -> str:
    return f"{shout(text)} ({celsius(fahrenheit):.0f} degrees)"
