from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Contact:
    name: str
    email: str


@dataclass(frozen=True)
class Note:
    author: str
    text: str


@dataclass(frozen=True)
class Order:
    sku: str
    quantity: int


def quoted(field: str) -> str:
    if any(c in field for c in ',"\n'):
        return '"' + field.replace('"', '""') + '"'
    else:
        return field


def row(fields: Sequence[str]) -> str:
    """One line of comma-separated values, each field quoted where it must be."""
    return ",".join(quoted(field) for field in fields)


def contact_row(contact: Contact) -> str:
    return row([contact.name, contact.email])


def note_row(note: Note) -> str:
    return row([note.author, note.text])


def order_row(order: Order) -> str:
    return row([order.sku, str(order.quantity)])
