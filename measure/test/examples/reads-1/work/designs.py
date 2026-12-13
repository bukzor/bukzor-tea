"""Both designs of each pair of packet reads-1, and the writer of their cases.

    python3 designs.py try     # each design at work/try/<slug>/{x,y}/, for scoring before the draw
    python3 designs.py build   # each pair at reads-1/<slug>/{a,b}/, sides by `secrets`, not printed
"""

import secrets
import sys
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
PACKET = HERE.parent

WHOLE = "This module is the whole codebase: no code outside it refers to it."
LIBRARY = (
    "This module is one part of a larger codebase:"
    " code not shown imports it and calls its functions."
)


class Pair(NamedTuple):
    premise: str
    module: str
    x: str
    y: str


PAIRS: dict[str, Pair] = {}

PAIRS["bundle-or-split--3-users-need-both--library"] = Pair(
    LIBRARY,
    "kitchen",
    '''\
def cups(millilitres: int) -> int:
    return (millilitres + 249) // 250


def heading(name: str) -> str:
    return name.title() + ":"


def card(millilitres: int, name: str) -> str:
    return f"{heading(name)} {cups(millilitres)} cups"


def shelf(millilitres: int, name: str) -> str:
    return f"{cups(millilitres)}c | {heading(name)}"


def menu(millilitres: int, name: str) -> str:
    return f"{heading(name)} ({cups(millilitres)} cups)"
''',
    '''\
def portion(millilitres: int, name: str) -> tuple[int, str]:
    return (millilitres + 249) // 250, name.title() + ":"


def card(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{caption} {amount} cups"


def shelf(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{amount}c | {caption}"


def menu(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{caption} ({amount} cups)"
''',
)

PAIRS["named-or-bare--1-site--library"] = Pair(
    LIBRARY,
    "sales",
    '''\
def commission(sale: float) -> float:
    return sale * 0.05
''',
    '''\
COMMISSION_RATE = 0.05


def commission(sale: float) -> float:
    return sale * COMMISSION_RATE
''',
)

PAIRS["all-lists-three-or-one--library"] = Pair(
    LIBRARY,
    "loans",
    '''\
__all__ = ["late_fee", "replacement", "penalty"]


def late_fee(days: int) -> float:
    if days > 14:
        return 2.5
    else:
        return 0.5


def replacement(pages: int) -> float:
    if pages > 300:
        return 20.0
    else:
        return 12.0


def penalty(days: int, pages: int) -> float:
    return late_fee(days) + replacement(pages)
''',
    '''\
__all__ = ["penalty"]


def late_fee(days: int) -> float:
    if days > 14:
        return 2.5
    else:
        return 0.5


def replacement(pages: int) -> float:
    if pages > 300:
        return 20.0
    else:
        return 12.0


def penalty(days: int, pages: int) -> float:
    return late_fee(days) + replacement(pages)
''',
)

PAIRS["with-or-without-composer--library"] = Pair(
    LIBRARY,
    "greenhouse",
    '''\
def water(celsius: float) -> float:
    if celsius > 25:
        return 3.0
    else:
        return 1.5


def light(month: int) -> int:
    if month > 10:
        return 14
    elif month > 4:
        return 0
    else:
        return 6


def schedule(celsius: float, month: int) -> str:
    return f"{water(celsius)} L, {light(month)} h"
''',
    '''\
def water(celsius: float) -> float:
    if celsius > 25:
        return 3.0
    else:
        return 1.5


def light(month: int) -> int:
    if month > 10:
        return 14
    elif month > 4:
        return 0
    else:
        return 6
''',
)

PAIRS["two-functions-or-one-with-flag--library"] = Pair(
    LIBRARY,
    "postage",
    '''\
def letter(grams: int) -> int:
    return 50 + grams * 2


def parcel(grams: int) -> int:
    return 90 + grams * 3
''',
    '''\
def postage(grams: int, parcel: bool) -> int:
    if parcel:
        return 90 + grams * 3
    else:
        return 50 + grams * 2
''',
)

PAIRS["four-steps-whole-or-split--whole-codebase"] = Pair(
    WHOLE,
    "kiln",
    '''\
def firing(load: int) -> int:
    if load > 40:
        heat = 300
    else:
        heat = 240
    if heat > 280:
        soak = heat + 30
    else:
        soak = heat + 15
    if soak > 320:
        cool = soak + 60
    else:
        cool = soak + 45
    if cool > 370:
        return cool + 20
    else:
        return cool + 10
''',
    '''\
def heat(load: int) -> int:
    if load > 40:
        return 300
    else:
        return 240


def soak(minutes: int) -> int:
    if minutes > 280:
        return minutes + 30
    else:
        return minutes + 15


def cool(minutes: int) -> int:
    if minutes > 320:
        return minutes + 60
    else:
        return minutes + 45


def finish(minutes: int) -> int:
    if minutes > 370:
        return minutes + 20
    else:
        return minutes + 10


def firing(load: int) -> int:
    return finish(cool(soak(heat(load))))
''',
)


def pyproject(packet: str, side: str) -> str:
    return (
        f"# {packet}, side {side}.\n"
        "[tool.pyright]\n"
        'pythonVersion = "3.14"\n'
    )


def write_case(case: Path, module: str, source: str, label: str) -> None:
    (case / "pkg").mkdir(parents=True, exist_ok=True)
    (case / "pkg" / f"{module}.py").write_text(source)
    (case / "pyproject.toml").write_text(pyproject("reads-1", label))


def try_all() -> None:
    for slug, pair in PAIRS.items():
        for label, source in (("x", pair.x), ("y", pair.y)):
            if source:
                write_case(HERE / "try" / slug / label, pair.module, source, label)


def build() -> None:
    for slug, pair in PAIRS.items():
        if not (pair.x and pair.y):
            continue
        sides = [pair.x, pair.y]
        if secrets.randbelow(2):
            sides.reverse()
        for label, source in zip("ab", sides):
            write_case(PACKET / slug / label, pair.module, source, label)
        (PACKET / slug / "premise.md").write_text(pair.premise + "\n")


def main() -> None:
    match sys.argv[1:]:
        case ["try"]:
            try_all()
        case ["build"]:
            build()
        case _:
            raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
