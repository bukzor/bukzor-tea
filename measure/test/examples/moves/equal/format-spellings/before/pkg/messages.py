def greet(name: str) -> str:
    return f"Hello, {name}!"


def balance(name: str, amount: int) -> str:
    return f"{name} owes {amount}"


def failure(code: int, reason: str) -> str:
    return f"error {code}: {reason}"
