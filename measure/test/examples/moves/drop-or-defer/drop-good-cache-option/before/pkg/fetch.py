from collections.abc import Callable


class Fetcher:
    def __init__(self, get: Callable[[str], str], clock: Callable[[], float]) -> None:
        self.get: Callable[[str], str] = get
        self.clock: Callable[[], float] = clock
        self.cached: dict[str, tuple[float, str]] = {}

    def fetch(self, url: str, cache: bool = False, ttl: float = 60.0) -> str:
        if cache and url in self.cached:
            fetched, body = self.cached[url]
            if self.clock() - fetched < ttl:
                return body
        body = self.get(url)
        if cache:
            self.cached[url] = (self.clock(), body)
        return body


def page(fetcher: Fetcher, path: str) -> str:
    return fetcher.fetch(f"https://example.com/{path}")


def feed(fetcher: Fetcher) -> str:
    return fetcher.fetch("https://example.com/feed.xml")
