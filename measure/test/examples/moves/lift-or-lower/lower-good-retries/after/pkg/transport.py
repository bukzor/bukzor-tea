from collections.abc import Callable


class Client:
    """Sends a request for a path and gives the response's body, trying `attempts` times before it times out."""

    def __init__(self, send: Callable[[str], str], attempts: int = 3) -> None:
        self.send: Callable[[str], str] = send
        self.attempts: int = attempts

    def get(self, path: str) -> str:
        for _ in range(self.attempts):
            try:
                return self.send(path)
            except TimeoutError:
                pass
        raise TimeoutError(path)
