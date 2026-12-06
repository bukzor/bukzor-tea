"""The wire: how a value is written as data, JSON's values, and read back."""

import json
from collections.abc import Callable, Mapping, Sequence
from dataclasses import fields, is_dataclass
from operator import attrgetter
from types import ModuleType
from typing import TypeIs

from .host import arguments_of, is_subscription, origin_of

get_field: Callable[[object, str], object] = getattr  # typed `object`, not `Any`
contents: Callable[[object], Mapping[str, object]] = vars  # likewise
name_of: Callable[[object], str] = attrgetter("__name__")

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


type Vocabulary = Mapping[str, Callable[..., object]]
"""The records a trace may hold, each by its class's bare name."""


def vocabulary(*modules: ModuleType) -> Vocabulary:
    """The record classes (dataclasses) the `modules` hold, by name. Two
    different classes of one name are an error.
    """
    known: dict[str, Callable[..., object]] = {}
    for module in modules:
        for name, form in contents(module).items():
            if is_record_type(form):
                kind = form.__name__
                if known.setdefault(kind, form) is not form:
                    raise ValueError(f"two record classes are named {kind}: {name}")
    return known


def written_name(subscription: object) -> str:
    """A class's bare name; a class given arguments, its name given theirs:
    `Sampled[Time, KeyDown]`.
    """
    origin = origin_of(subscription)
    if origin is None:
        return name_of(subscription)
    else:
        arguments = ", ".join(map(written_name, arguments_of(subscription)))
        return f"{name_of(origin)}[{arguments}]"


def encode(value: object) -> Data:
    """`value` as data: a sequence as a list, a class (a subscription) as its
    bare name, and a record (a dataclass) as a dict of its class's name to a
    dict of its fields.
    """
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [encode(item) for item in value]
    elif is_subscription(value):
        return written_name(value)
    elif is_dataclass(value):
        return {
            type(value).__name__: {
                f.name: encode(get_field(value, f.name)) for f in fields(value)
            }
        }
    else:
        raise AssertionError(value)


def decode(data: object, known: Vocabulary) -> object:
    """The value `data` writes, as `encode` writes it; a list is read as a
    tuple. A record is built only of a class in `known`. A class is read as the
    name it is written as: a string cannot say that it names one.
    """
    if data is None or isinstance(data, bool | int | str):
        return data
    elif is_sequence(data):
        return tuple(decode(item, known) for item in data)
    elif is_mapping(data):
        ((name, values),) = data.items()
        if name not in known:
            raise ValueError(f"a trace holds {name}, which is not a known record")
        assert is_mapping(values), data
        return known[name](**{f: decode(v, known) for f, v in values.items()})
    else:
        raise AssertionError(data)


def same(a: object, b: object) -> bool:
    """`a` and `b` are written the same. So True is not 1, and a tuple is a list."""
    return json.dumps(encode(a)) == json.dumps(encode(b))
