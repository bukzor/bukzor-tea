import json
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Row:
    name: str
    amount: int


def to_csv(rows: list[Row]) -> str:
    return "\n".join(f"{row.name},{row.amount}" for row in rows)


def to_json(rows: list[Row]) -> str:
    return json.dumps([{"name": row.name, "amount": row.amount} for row in rows])


def export(rows: list[Row], fmt: Literal["csv", "json"]) -> str:
    if fmt == "csv":
        return to_csv(rows)
    return to_json(rows)
