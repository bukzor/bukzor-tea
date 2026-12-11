def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"


def forecast(fahrenheit: float) -> str:
    return f"{celsius(fahrenheit):.0f} degrees"


def alarm(room: str) -> str:
    return shout(f"fire in the {room}")
