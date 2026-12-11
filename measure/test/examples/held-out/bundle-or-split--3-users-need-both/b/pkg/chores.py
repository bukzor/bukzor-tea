def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> str:
    degrees, title = prepare(fahrenheit, text)
    return f"{title} {degrees:.0f}C"


def ticker(fahrenheit: float, text: str) -> str:
    degrees, title = prepare(fahrenheit, text)
    return f"{degrees:.1f}C | {title}"


def headline(fahrenheit: float, text: str) -> str:
    degrees, title = prepare(fahrenheit, text)
    return f"{title} ({degrees:.0f} degrees)"
