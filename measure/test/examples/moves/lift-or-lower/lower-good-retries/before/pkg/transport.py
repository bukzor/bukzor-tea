from collections.abc import Callable


class Client:
    """Sends a request for a path and gives the response's body."""

    def __init__(self, send: Callable[[str], str]) -> None:
        self.send: Callable[[str], str] = send

    def get(self, path: str) -> str:
        return self.send(path)
