from collections.abc import Callable


class Fetcher:
    def __init__(self, get: Callable[[str], str]) -> None:
        self.get: Callable[[str], str] = get

    def fetch(self, url: str) -> str:
        return self.get(url)


def page(fetcher: Fetcher, path: str) -> str:
    return fetcher.fetch(f"https://example.com/{path}")


def feed(fetcher: Fetcher) -> str:
    return fetcher.fetch("https://example.com/feed.xml")
