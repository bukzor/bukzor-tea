from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    name: str
    email: str


class Directory:
    def __init__(self, users: Mapping[int, User]) -> None:
        self.users: Mapping[int, User] = users

    def load(self, id: int | str | None) -> User:
        if id is None:
            raise KeyError(id)
        return self.users[int(id)]

    def link(self, id: int | str | None) -> str:
        if id is None:
            return ""
        return f"/u/{int(id)}"

    def display_name(self, id: int | str | None) -> str:
        if id is None:
            return "nobody"
        return self.load(id).name

    def mention(self, id: int | str | None) -> str:
        return f"[{self.display_name(id)}]({self.link(id)})"
