from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    name: str
    email: str


class Directory:
    def __init__(self, users: Mapping[int, User]) -> None:
        self.users: Mapping[int, User] = users

    def load(self, id: int) -> User:
        return self.users[id]

    def link(self, id: int) -> str:
        return f"/u/{id}"

    def display_name(self, id: int) -> str:
        return self.load(id).name

    def mention(self, id: int) -> str:
        return f"[{self.display_name(id)}]({self.link(id)})"
