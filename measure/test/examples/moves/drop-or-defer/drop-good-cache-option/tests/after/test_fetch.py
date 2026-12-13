import pytest
from pkg.fetch import Fetcher, feed, page


class Web:
    """A `get` that counts its calls, and serves a body that changes by call."""

    def __init__(self):
        self.calls = []

    def __call__(self, url):
        self.calls.append(url)
        return f"{url}#{len(self.calls)}"


# The side's interface, adapted: a fetcher from its get function.
def make(web):
    return Fetcher(web)


# The same requirements are tested on both sides below (R1..R3).


def test_r1_each_fetch_calls_get_and_returns_its_body():
    web = Web()
    fetcher = make(web)
    assert fetcher.fetch("u") == "u#1"
    assert fetcher.fetch("u") == "u#2"
    assert fetcher.fetch("v") == "v#3"
    assert web.calls == ["u", "u", "v"]


def test_r2_page_fetches_a_path_of_example_com():
    web = Web()
    assert page(make(web), "a/b") == "https://example.com/a/b#1"
    assert web.calls == ["https://example.com/a/b"]


def test_r3_feed_fetches_the_feed_xml_of_example_com():
    web = Web()
    assert feed(make(web)) == "https://example.com/feed.xml#1"
    assert web.calls == ["https://example.com/feed.xml"]


def test_d2_a_fetcher_takes_no_clock_and_fetch_takes_no_cache_option():
    web = Web()
    with pytest.raises(TypeError):
        Fetcher(web, lambda: 0.0)  # type: ignore[call-arg]
    fetcher = Fetcher(web)
    with pytest.raises(TypeError):
        fetcher.fetch("u", cache=True)  # type: ignore[call-arg]
    with pytest.raises(TypeError):
        fetcher.fetch("u", ttl=5.0)  # type: ignore[call-arg]
    assert web.calls == []
