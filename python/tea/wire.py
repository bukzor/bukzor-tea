"""The wire: how a value is written as data, JSON's values, and read back."""

import json
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass
from types import ModuleType
from typing import TypeIs

from .machine import Placed

contents: Callable[[object], Mapping[str, object]] = vars  # typed `object`, not `Any`
get_field: Callable[[object, str], object] = getattr  # likewise

type Data = None | bool | int | str | list[Data] | dict[str, Data]


def is_sequence(value: object) -> TypeIs[Sequence[object]]:
    return isinstance(value, list | tuple)


def is_mapping(value: object) -> TypeIs[Mapping[str, object]]:
    """A dict is a mapping from str. Assumed, not checked: it is asked only of
    what `json.loads` gave, whose keys are always str.
    """
    return isinstance(value, dict)


def is_dataclass_type(form: object) -> TypeIs[Callable[..., object]]:
    return isinstance(form, type) and is_dataclass(form)


@dataclass(frozen=True)
class Vocabulary:
    """The classes a trace's values may be built of, each by its bare name; and,
    by index, the vocabulary what is at each place is read in, which beyond
    them is this one. So a place names its part's vocabulary
    (`places=(first, second)`), and two parts' classes of one name are told
    apart by place.
    """

    classes: Mapping[str, Callable[..., object]]
    places: Sequence[Vocabulary] = ()


def vocabulary(*modules: ModuleType) -> Vocabulary:
    """The dataclasses the `modules` hold, by name. Two different classes of
    one name are an error.
    """
    known: dict[str, Callable[..., object]] = {}
    for module in modules:
        for form in contents(module).values():
            if is_dataclass_type(form):
                kind = form.__name__
                if (seen := known.setdefault(kind, form)) is not form:
                    raise ValueError(
                        f"two dataclasses are named {kind}, in {seen.__module__} "
                        + f"and in {form.__module__}: read each part's by its "
                        + "place, `Vocabulary(classes, places=(first, "
                        + "second))`, which reads only a value kept in its "
                        + "place; or rename one"
                    )
    return Vocabulary(known)


def encode(value: object) -> Data:
    """`value` as data: a sequence as a list, a class as its bare name, and a
    dataclass's instance as a dict of its class's name to a dict of its fields.
    """
    if value is None or isinstance(value, bool | int | str):
        return value
    elif is_sequence(value):
        return [encode(item) for item in value]
    elif isinstance(value, type):
        return value.__name__
    elif is_dataclass(value):
        return {
            type(value).__name__: {
                f.name: encode(get_field(value, f.name)) for f in fields(value)
            }
        }
    else:
        raise AssertionError(
            f"{value!r}: the wire writes None, a boolean, an integer, a string, "
            + "a sequence, a class or a dataclass instance, and nothing else"
        )


def decode(data: object, known: Vocabulary) -> object:
    """The value `data` writes, as `encode` writes it; a list is read as a
    tuple. An instance is built only of a class in `known`, by its constructor
    given every field: one with a field it does not take (`init=False`) is not
    read back. A class is read as the name it is written as: a string cannot say
    that it names one. An instance's fields are read in the vocabulary `known`
    gives for its place, if it is at one.
    """
    if data is None or isinstance(data, bool | int | str):
        return data
    elif is_sequence(data):
        return tuple(decode(item, known) for item in data)
    elif is_mapping(data):
        ((name, values),) = data.items()
        if name not in known.classes:
            raise ValueError(
                f"a trace holds {name}, which is not a known class: "
                + "add the module that defines it to the vocabulary"
            )
        assert is_mapping(values), data
        kind = known.classes[name]
        inner = known
        if kind is Placed and (place := values["place"]) in range(len(known.places)):
            assert isinstance(place, int), data
            inner = known.places[place]
        return kind(**{f: decode(v, inner) for f, v in values.items()})
    else:
        raise AssertionError(data)


def same(a: object, b: object) -> bool:
    """`a` and `b` are written the same. So True is not 1, and a tuple is a list."""
    return json.dumps(encode(a)) == json.dumps(encode(b))
