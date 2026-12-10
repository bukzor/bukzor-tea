"""A claim ledger's claims (`Skill(llm-claims)`), and the tests that certify them.

A test certifies the claim its name spells: `test_regroup` and
`test_regroup__with_exits` certify REGROUP. A double underscore ends the
label, since a label's words are joined by single ones.
"""

import re
from dataclasses import dataclass

# A definition site: the label, its sigil, any parenthesized marks such as
# `(todo)` or a date, then `:` or `<-`. A bullet that merely opens with a label
# (`* DIRECT (direct or transitive)`) defines nothing.
CLAIM = re.compile(
    r"^\s*[*-]\s+(~~)?([A-Z][A-Z0-9_]*)[?!+]*(?:~~)?(?:\s+\([^)]*\))*\s*(?::|<-)",
    re.MULTILINE,
)


@dataclass(frozen=True)
class Claims:
    live: frozenset[str]
    retracted: frozenset[str]


def claims(text: str) -> Claims:
    found: list[tuple[str, str]] = CLAIM.findall(text)
    return Claims(
        live=frozenset(label for struck, label in found if not struck),
        retracted=frozenset(label for struck, label in found if struck),
    )


def claim_of(test: str) -> str:
    name = test.split("[")[0].removeprefix("test_")
    return name.split("__")[0].upper()


def verdicts(found: Claims, outcomes: dict[str, bool]) -> list[tuple[str, str, str]]:
    """(status, label, test) per test: live claims first, by label, then the
    tests that certify a retracted claim or none."""
    rows: list[tuple[int, str, str, str]] = []
    for test, passed in outcomes.items():
        label = claim_of(test)
        if label in found.live:
            rows.append((0, "PASS" if passed else "FAIL", label, test))
        elif label in found.retracted:
            rows.append((1, "RETRACTED", label, test))
        else:
            rows.append((2, "NO CLAIM", label, test))
    return [
        (status, label, test)
        for _, status, label, test in sorted(rows, key=lambda r: (r[0], r[2], r[3]))
    ]
