def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"
