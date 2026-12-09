def read_port(env: dict[str, str]) -> int:
    return int(env.get("PORT", "8080"))


def greeting(user: str) -> str:
    return f"Hello, {user}!"


def serve(env: dict[str, str]) -> str:
    return f"listening on {read_port(env)}"


def welcome(user: str) -> str:
    return greeting(user)
