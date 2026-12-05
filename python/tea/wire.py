"""Data: the form a value takes on the wire and in a trace, how a typed value is
written as data, and how data is checked to be of a type.

A program never sees `Data` or a kind's name as a string. They exist here,
where a value crosses to or from the outside: an event's value, a response's
outcome, a trace's lines.
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import fields, is_dataclass
from typing import TypeIs

type Data = None | bool | int | str | list[Data] | dict[str, Data]

get_field: Callable[[object, str], object] = getattr
"""`getattr`, typed to return the unknown value it is, not `Any`."""


def equal(a: Data, b: Data) -> bool:
    """The spec's equality of data, which is not Python's `==`.

    `True == 1` in Python, and here they differ: two data are equal only when
    they are the same kind of JSON value. Dicts compare in any key order.
    """
    match a, b:
        case list(), list():
            return len(a) == len(b) and all(map(equal, a, b))
        case dict(), dict():
            return a.keys() == b.keys() and all(equal(a[key], b[key]) for key in a)
        case _:
            return type(a) is type(b) and a == b


def is_sequence(value: object) -> TypeIs[Sequence[object]]:
    return isinstance(value, list | tuple)


def is_mapping(value: object) -> TypeIs[Mapping[str, object]]:
    return isinstance(value, dict)


def encode(value: object) -> Data:
    """`value` as data. A record (a dataclass) is a dict of its fields, and a
    sequence is a list.
    """
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [encode(item) for item in value]
    elif is_dataclass(value):
        return {f.name: encode(get_field(value, f.name)) for f in fields(value)}
    else:
        raise AssertionError(value)


def encode_kind(value: object) -> Data:
    """A value whose kind (its class) is the point, a command or a subscription,
    as data: its kind's name, alone if the kind has no field, else a dict of it to
    its one field, encoded the same way. Any other value is as `encode` has it.
    """
    if not is_dataclass(value):
        return encode(value)
    name = type(value).__name__
    match fields(value):
        case ():
            return name
        case (field,):
            return {name: encode_kind(get_field(value, field.name))}
        case many:
            raise AssertionError(value, many)


def is_of(value: Data, form: object) -> bool:
    """`value` has the type `form` names, exactly: a NewType names its supertype,
    and None names itself.
    """
    if form is None:
        return value is None
    else:
        return type(value) is getattr(form, "__supertype__", form)


def as_data(value: object) -> Data:
    """`value`, a parsed JSON value, checked to be data: no float anywhere."""
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [as_data(item) for item in value]
    elif is_mapping(value):
        return {key: as_data(item) for key, item in value.items()}
    else:
        raise AssertionError(value)
