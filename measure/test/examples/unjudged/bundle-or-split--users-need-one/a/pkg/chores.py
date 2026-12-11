def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"


def forecast(fahrenheit: float) -> str:
    degrees, _ = prepare(fahrenheit, "")
    return f"{degrees:.0f} degrees"


def alarm(room: str) -> str:
    _, loud = prepare(0.0, f"fire in the {room}")
    return loud
