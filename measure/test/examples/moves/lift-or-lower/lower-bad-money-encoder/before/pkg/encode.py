import json

type Json = None | bool | int | float | str | list[Json] | dict[str, Json]


def encode(value: Json) -> str:
    return json.dumps(value)
