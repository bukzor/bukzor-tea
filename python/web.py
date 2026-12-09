"""What a program may cause on the web, as Elm's `Http.get` with `expectString`:
that the text at a URL be got; and what follows, `Got` or `GetFailed`. And two
host modules that perform it: one over `urllib`, and one that answers from a
table, for tests.
"""

from collections.abc import Callable, Mapping
from contextlib import AbstractContextManager
from dataclasses import dataclass
from typing import IO, NewType
from urllib.request import urlopen

from tea import hosting

Url = NewType("Url", str)

open_url: Callable[[str], AbstractContextManager[IO[bytes]]] = urlopen  # not `Any`


@dataclass(frozen=True)
class Get:
    """That the text at `url` be got. What follows is a `Got` or a `GetFailed`."""

    url: Url


@dataclass(frozen=True)
class Got:
    """The text at `url` was got: `text`."""

    url: Url
    text: str


@dataclass(frozen=True)
class GetFailed:
    """The text at `url` could not be got."""

    url: Url


type Perform = Callable[[Get, hosting.Give], None]
"""A host module's performing of a `Get`."""


def fetching(get: Get, give: hosting.Give) -> None:
    """Get the text at `get.url` by `urllib`, as UTF-8, before returning."""
    try:
        with open_url(get.url) as response:
            text = response.read().decode()
    except OSError, UnicodeDecodeError:
        give(GetFailed(get.url))
    else:
        give(Got(get.url, text))


def answering(table: Mapping[Url, str]) -> Perform:
    """Answer each `Get` from `table`: the text it holds for the URL, or a
    failure for a URL it lacks.
    """

    def answer(get: Get, give: hosting.Give) -> None:
        if get.url in table:
            give(Got(get.url, table[get.url]))
        else:
            give(GetFailed(get.url))

    return answer
