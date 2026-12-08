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


def row(fields: Sequence[str]) -> str:
    """One line of comma-separated values, the fields as given. Quoting is deferred."""
    return ",".join(fields)


def contact_row(contact: Contact) -> str:
    name = contact.name
    if any(c in name for c in ',"\n'):
        name = '"' + name.replace('"', '""') + '"'
    return row([name, contact.email])


def note_row(note: Note) -> str:
    author, text = note.author, note.text
    if any(c in author for c in ',"\n'):
        author = '"' + author.replace('"', '""') + '"'
    if any(c in text for c in ',"\n'):
        text = '"' + text.replace('"', '""') + '"'
    return row([author, text])


def order_row(order: Order) -> str:
    return row([order.sku, str(order.quantity)])
