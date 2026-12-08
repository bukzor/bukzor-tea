from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    username: str
    display_name: str
    tags: tuple[str, ...]


def check_username(name: str) -> str:
    if not (3 <= len(name) <= 20 and name.isalnum() and name.islower()):
        raise ValueError(name)
    return name


def check_display_name(name: str) -> str:
    name = name.strip()
    if not (1 <= len(name) <= 50 and name.isprintable()):
        raise ValueError(name)
    return name


def check_tag(tag: str) -> str:
    if not (1 <= len(tag) <= 20 and tag.replace("-", "").isalnum() and tag.islower()):
        raise ValueError(tag)
    return tag


def profile(username: str, display_name: str, tags: list[str]) -> Profile:
    return Profile(check_username(username), check_display_name(display_name), tuple(check_tag(t) for t in tags))
