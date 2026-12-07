"""The book of the Elm guide's "HTTP": it gets the text of a book as it starts,
and shows that it is loading, that it failed, or the text.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import override

import web
from tea import tea

URL = web.Url("https://elm-lang.org/assets/public-opinion.txt")


@dataclass(frozen=True)
class Failure:
    pass


@dataclass(frozen=True)
class Loading:
    pass


@dataclass(frozen=True)
class Success:
    full_text: str


type State = Failure | Loading | Success
type Message = tea.Started | web.Got | web.GetFailed


@dataclass(frozen=True)
class Book(tea.Machine[State, Message, str, web.Get]):
    @override
    def init(self) -> State:
        return Loading()

    @override
    def update(self, state: State, message: Message) -> tea.Next[State, web.Get]:
        match message:
            case tea.Started():
                return state, (web.Get(URL),)
            case web.Got(_, full_text):
                return Success(full_text), ()
            case web.GetFailed():
                return Failure(), ()

    @override
    def subscriptions(self, state: State) -> Sequence[tea.Each[Message]]:
        return (tea.Each(tea.Started), tea.Each(web.Got), tea.Each(web.GetFailed))

    @override
    def view(self, state: State) -> str:
        match state:
            case Failure():
                return "I was unable to load your book."
            case Loading():
                return "Loading..."
            case Success(full_text):
                return full_text
