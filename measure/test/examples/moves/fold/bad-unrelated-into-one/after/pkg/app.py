def setup(env: dict[str, str], user: str) -> tuple[int, str]:
    return int(env.get("PORT", "8080")), f"Hello, {user}!"


def serve(env: dict[str, str]) -> str:
    port, _ = setup(env, "")
    return f"listening on {port}"


def welcome(user: str) -> str:
    _, text = setup({}, user)
    return text
