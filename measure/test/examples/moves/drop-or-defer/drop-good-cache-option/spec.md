# Requirements: fetching pages (`pkg.fetch`)

A `Fetcher` is built from a `get` function (url to body), and fetches urls
through it.

- R1 `fetcher.fetch(url)` returns `get(url)`, calling `get` each time it is
  asked: two fetches of one url call `get` twice, and a changed body shows.
- R2 `page(fetcher, path)` fetches `"https://example.com/" + path`, and
  returns its body.
- R3 `feed(fetcher)` fetches `"https://example.com/feed.xml"`, and returns
  its body.

## Where the sides differ

- D1 before: a `Fetcher` is also built with a `clock` (`Fetcher(get,
  clock)`), and `fetch(url, cache=False, ttl=60.0)` may cache. With
  `cache=True` the body is kept by url, with the time `clock()` gave; a later
  `fetch(url, cache=True)` asked while `clock() - kept_time < ttl` returns the
  kept body without calling `get`; at `ttl` or more it calls `get`, keeps the
  new body and time, and returns it. A cached url is cached apart from the
  others. With `cache=False` the cache is neither read nor written, whatever
  is kept. Its `page` and `feed` do not cache.
- D2 after: `Fetcher(get)` takes no clock, and `fetch(url)` takes no `cache`
  or `ttl` (passing `cache` is a `TypeError`); nothing is kept.
