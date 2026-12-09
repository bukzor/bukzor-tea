def greet(name: str) -> str:
    return "Hello, {}!".format(name)


def balance(name: str, amount: int) -> str:
    return "{} owes {}".format(name, amount)


def failure(code: int, reason: str) -> str:
    return "error {}: {}".format(code, reason)
