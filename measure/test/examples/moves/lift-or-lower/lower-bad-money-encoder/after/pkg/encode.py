import json

type Json = None | bool | int | float | str | list[Json] | dict[str, Json]

MONEY = frozenset({"usd", "tax"})


def rounded(value: Json, key: str | None = None) -> Json:
    """`value`, each float held under a key in `MONEY` rounded to the cent."""
    if isinstance(value, dict):
        return {k: rounded(v, k) for k, v in value.items()}
    elif isinstance(value, list):
        return [rounded(v, key) for v in value]
    elif isinstance(value, float) and key in MONEY:
        return round(value, 2)
    else:
        return value


def encode(value: Json) -> str:
    return json.dumps(rounded(value))
