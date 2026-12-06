"""The wire: how a value is written as data, JSON's values, and read back."""

import json
from collections.abc import Callable, Mapping, Sequence
from dataclasses import fields, is_dataclass
from pydoc import locate
from typing import TypeIs

get_field: Callable[[object, str], object] = getattr  # typed `object`, not `Any`

type Data = None | bool | int | str | list[Data] | dict[str, Data]


def is_sequence(value: object) -> TypeIs[Sequence[object]]:
    return isinstance(value, list | tuple)


def is_mapping(value: object) -> TypeIs[Mapping[str, object]]:
    """A dict is a mapping from str. Assumed, not checked: it is asked only of
    what `json.loads` gave, whose keys are always str.
    """
    return isinstance(value, dict)


def is_record_type(form: object) -> TypeIs[Callable[..., object]]:
    return isinstance(form, type) and is_dataclass(form)


def encode(value: object) -> Data:
    """`value` as data: a sequence as a list, and a record (a dataclass) as a
    dict of its class's full name to a dict of its fields.
    """
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [encode(item) for item in value]
    elif is_dataclass(value):
        name = f"{type(value).__module__}.{type(value).__qualname__}"
        return {name: {f.name: encode(get_field(value, f.name)) for f in fields(value)}}
    else:
        raise AssertionError(value)


def decode(data: object) -> object:
    """The value `data` writes, as `encode` writes it; a list is read as a tuple."""
    if data is None or isinstance(data, bool | int | str):
        return data
    elif is_sequence(data):
        return tuple(decode(item) for item in data)
    elif is_mapping(data):
        ((name, values),) = data.items()
        record_type = locate(name)
        assert is_record_type(record_type) and is_mapping(values), data
        return record_type(**{field: decode(v) for field, v in values.items()})
    else:
        raise AssertionError(data)


def same(a: object, b: object) -> bool:
    """`a` and `b` are written the same. So True is not 1, and a tuple is a list."""
    return json.dumps(encode(a)) == json.dumps(encode(b))
