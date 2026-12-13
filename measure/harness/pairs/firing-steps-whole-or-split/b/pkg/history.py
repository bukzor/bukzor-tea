"""The kilns' log: past firings, and when each kiln is due for upkeep."""

from dataclasses import dataclass
from datetime import date

FIRINGS_BETWEEN_SERVICES = 40
ELEMENT_HOURS = 300


@dataclass(frozen=True)
class Fired:
    kiln: str
    day: date
    minutes: int
    top_celsius: int


def of_kiln(log: list[Fired], kiln: str) -> list[Fired]:
    return sorted((f for f in log if f.kiln == kiln), key=lambda f: f.day)


def last_fired(log: list[Fired], kiln: str) -> date | None:
    fired = of_kiln(log, kiln)
    return fired[-1].day if fired else None


def element_hours(log: list[Fired], kiln: str) -> float:
    """Hours the elements have run, counting firings above 1000 C double."""
    minutes = sum(
        f.minutes * (2 if f.top_celsius > 1000 else 1) for f in of_kiln(log, kiln)
    )
    return round(minutes / 60, 1)


def service_due(log: list[Fired], kiln: str) -> bool:
    fired = of_kiln(log, kiln)
    return (
        len(fired) >= FIRINGS_BETWEEN_SERVICES
        or element_hours(log, kiln) >= ELEMENT_HOURS
    )


def average_minutes(log: list[Fired], kiln: str) -> int:
    fired = of_kiln(log, kiln)
    if not fired:
        raise ValueError(f"{kiln} has never been fired")
    return round(sum(f.minutes for f in fired) / len(fired))
