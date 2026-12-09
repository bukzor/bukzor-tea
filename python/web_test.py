from pathlib import Path

import web
from tea import hosting


def given(perform: web.Perform, get: web.Get) -> list[hosting.Event]:
    events: list[hosting.Event] = []
    perform(get, events.append)
    return events


class DescribeAnswering:
    def it_gives_the_text_its_table_holds_for_the_url(self):
        url = web.Url("https://example.org/a")

        assert given(web.answering({url: "a"}), web.Get(url)) == [web.Got(url, "a")]

    def it_fails_a_url_its_table_lacks(self):
        url = web.Url("https://example.org/a")

        assert given(web.answering({}), web.Get(url)) == [web.GetFailed(url)]


class DescribeFetching:
    """Over `file:` URLs only: no test touches the network."""

    def it_gives_the_text_at_the_url(self, tmp_path: Path):
        path = tmp_path / "book.txt"
        _ = path.write_text("a book", encoding="utf-8")
        url = web.Url(path.as_uri())

        assert given(web.fetching, web.Get(url)) == [web.Got(url, "a book")]

    def it_fails_a_url_it_cannot_read(self, tmp_path: Path):
        url = web.Url((tmp_path / "missing.txt").as_uri())

        assert given(web.fetching, web.Get(url)) == [web.GetFailed(url)]
