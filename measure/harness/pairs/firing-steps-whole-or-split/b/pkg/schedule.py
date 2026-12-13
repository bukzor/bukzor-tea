"""A firing as the kiln controller's program, with its time and its cost."""

from datetime import datetime, timedelta

from .firing import Segment, firing
from .kilns import Kiln, choose
from .loads import Load

PENCE_PER_KWH = 28
DUTY = 0.6


def program(segments: list[Segment]) -> list[str]:
    """One controller line per segment: number, target, and minutes."""
    return [
        f"Seg {n}: {s.name} to {s.celsius} C over {s.minutes} min"
        for n, s in enumerate(segments, start=1)
    ]


def total_minutes(segments: list[Segment]) -> int:
    return sum(s.minutes for s in segments)


def clock(minutes: int) -> str:
    """Minutes as `h:mm`."""
    return f"{minutes // 60}:{minutes % 60:02d}"


def cost_pence(kiln: Kiln, segments: list[Segment]) -> int:
    """Electricity for the heating segments; cooling draws nothing."""
    heating = sum(s.minutes for s in segments if s.name != "cool")
    return round(kiln.kilowatts * DUTY * heating / 60 * PENCE_PER_KWH)


def plan(load: Load, start: datetime) -> dict[str, object]:
    """Everything the studio sheet shows for a firing."""
    segments = firing(load)
    kiln = choose(load)
    minutes = total_minutes(segments)
    return {
        "kiln": kiln.name,
        "program": program(segments),
        "duration": clock(minutes),
        "done": (start + timedelta(minutes=minutes)).strftime("%a %H:%M"),
        "cost_pence": cost_pence(kiln, segments),
    }
