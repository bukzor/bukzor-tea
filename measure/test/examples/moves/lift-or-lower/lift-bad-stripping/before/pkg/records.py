from dataclasses import dataclass

from .fields import split


@dataclass(frozen=True)
class Person:
    name: str
    age: int


@dataclass(frozen=True)
class Address:
    street: str
    city: str
    postcode: str


@dataclass(frozen=True)
class Order:
    sku: str
    quantity: int


def person(line: str) -> Person:
    name, age = split(line)
    return Person(name, int(age))


def address(line: str) -> Address:
    street, city, postcode = split(line)
    return Address(street, city, postcode)


def order(line: str) -> Order:
    sku, quantity = split(line)
    return Order(sku, int(quantity))
