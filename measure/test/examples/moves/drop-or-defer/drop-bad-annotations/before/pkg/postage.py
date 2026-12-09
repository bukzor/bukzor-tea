from dataclasses import dataclass


@dataclass(frozen=True)
class Parcel:
    weight_kg: float
    fragile: bool


@dataclass(frozen=True)
class Rate:
    per_kg: float
    fragile_fee: float


def cost(parcel: Parcel, rate: Rate) -> float:
    fee = rate.fragile_fee if parcel.fragile else 0.0
    return parcel.weight_kg * rate.per_kg + fee


def total(parcels: list[Parcel], rate: Rate) -> float:
    return sum(cost(parcel, rate) for parcel in parcels)
