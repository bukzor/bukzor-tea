from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    username: str
    display_name: str
    tags: tuple[str, ...]


def check(
    value: str, *, shortest: int, longest: int, strip: bool = False, word: bool = False, hyphens: bool = False
) -> str:
    """`value`, stripped if `strip`, of a length in bounds; if `word`, lowercase letters and digits, and hyphens
    if `hyphens`; else printable."""
    if strip:
        value = value.strip()
    if not shortest <= len(value) <= longest:
        raise ValueError(value)
    if word:
        letters = value.replace("-", "") if hyphens else value
        if not (letters.isalnum() and value.islower()):
            raise ValueError(value)
    elif not value.isprintable():
        raise ValueError(value)
    return value


def check_username(name: str) -> str:
    return check(name, shortest=3, longest=20, word=True)


def check_display_name(name: str) -> str:
    return check(name, shortest=1, longest=50, strip=True)


def check_tag(tag: str) -> str:
    return check(tag, shortest=1, longest=20, word=True, hyphens=True)


def profile(username: str, display_name: str, tags: list[str]) -> Profile:
    return Profile(check_username(username), check_display_name(display_name), tuple(check_tag(t) for t in tags))
