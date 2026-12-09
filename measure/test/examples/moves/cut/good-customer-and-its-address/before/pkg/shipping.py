from dataclasses import dataclass


@dataclass(frozen=True)
class Address:
    street: str
    city: str
    postcode: str

    def label(self) -> str:
        return f"{self.street}\n{self.city} {self.postcode.upper()}"

    def in_zone(self, prefixes: tuple[str, ...]) -> bool:
        return self.postcode.upper().startswith(prefixes)


@dataclass(frozen=True)
class Warehouse:
    name: str
    address: Address


@dataclass(frozen=True)
class Customer:
    name: str
    email: str
    street: str
    city: str
    postcode: str

    def greeting(self) -> str:
        return f"Dear {self.name},"

    def label(self) -> str:
        return f"{self.name}\n{self.street}\n{self.city} {self.postcode.upper()}"

    def in_zone(self, prefixes: tuple[str, ...]) -> bool:
        return self.postcode.upper().startswith(prefixes)


def shipping_label(customer: Customer, warehouse: Warehouse) -> str:
    return f"From: {warehouse.name}\n{warehouse.address.label()}\n\nTo: {customer.label()}"


def deliverable(customer: Customer, warehouse: Warehouse, zones: tuple[str, ...]) -> bool:
    return customer.in_zone(zones) and warehouse.address.in_zone(zones)
