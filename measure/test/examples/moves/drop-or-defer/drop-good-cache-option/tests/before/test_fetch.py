from pkg.fetch import Fetcher, feed, page


class Web:
    """A `get` that counts its calls, and serves a body that changes by call."""

    def __init__(self):
        self.calls = []

    def __call__(self, url):
        self.calls.append(url)
        return f"{url}#{len(self.calls)}"


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


# The side's interface, adapted: a fetcher from its get function.
def make(web):
    return Fetcher(web, lambda: 0.0)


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


def test_d1_page_and_feed_do_not_cache():
    web = Web()
    fetcher = make(web)
    page(fetcher, "a")
    page(fetcher, "a")
    feed(fetcher)
    feed(fetcher)
    assert len(web.calls) == 4


def test_d1_a_cached_fetch_within_ttl_returns_the_kept_body_without_calling_get():
    web, clock = Web(), Clock()
    fetcher = Fetcher(web, clock)
    assert fetcher.fetch("u", cache=True) == "u#1"
    clock.now = 59.0
    assert fetcher.fetch("u", cache=True) == "u#1"
    assert web.calls == ["u"]


def test_d1_a_cached_fetch_at_or_past_ttl_calls_get_again_and_keeps_the_new_body():
    web, clock = Web(), Clock()
    fetcher = Fetcher(web, clock)
    fetcher.fetch("u", cache=True)
    clock.now = 60.0  # the ttl itself is stale
    assert fetcher.fetch("u", cache=True) == "u#2"
    clock.now = 100.0  # fresh again, from the time of the refetch
    assert fetcher.fetch("u", cache=True) == "u#2"
    clock.now = 120.0
    assert fetcher.fetch("u", cache=True) == "u#3"
    assert web.calls == ["u", "u", "u"]


def test_d1_ttl_is_the_one_given():
    web, clock = Web(), Clock()
    fetcher = Fetcher(web, clock)
    fetcher.fetch("u", cache=True, ttl=5.0)
    clock.now = 4.0
    assert fetcher.fetch("u", cache=True, ttl=5.0) == "u#1"
    clock.now = 5.0
    assert fetcher.fetch("u", cache=True, ttl=5.0) == "u#2"
    clock.now = 6.0
    assert fetcher.fetch("u", cache=True, ttl=100.0) == "u#2"


def test_d1_each_url_is_cached_apart():
    web, clock = Web(), Clock()
    fetcher = Fetcher(web, clock)
    assert fetcher.fetch("u", cache=True) == "u#1"
    assert fetcher.fetch("v", cache=True) == "v#2"
    assert fetcher.fetch("u", cache=True) == "u#1"
    assert fetcher.fetch("v", cache=True) == "v#2"
    assert web.calls == ["u", "v"]


def test_d1_without_cache_the_cache_is_neither_read_nor_written():
    web, clock = Web(), Clock()
    fetcher = Fetcher(web, clock)
    assert fetcher.fetch("u") == "u#1"
    assert fetcher.fetch("u", cache=True) == "u#2"  # the uncached fetch kept nothing
    assert fetcher.fetch("u", cache=False) == "u#3"  # and a kept body is not read
    assert fetcher.fetch("u", cache=True) == "u#2"  # nor changed
