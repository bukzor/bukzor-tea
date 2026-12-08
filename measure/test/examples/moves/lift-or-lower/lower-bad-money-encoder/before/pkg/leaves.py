from dataclasses import dataclass

from .encode import Json, encode


@dataclass(frozen=True)
class Price:
    usd: float
    tax: float


@dataclass(frozen=True)
class Place:
    name: str
    lat: float
    lon: float


def price_json(p: Price) -> Json:
    return {"usd": round(p.usd, 2), "tax": round(p.tax, 2)}


def place_json(p: Place) -> Json:
    return {"name": p.name, "lat": p.lat, "lon": p.lon}


def shop_json(prices: list[Price], place: Place) -> str:
    return encode({"prices": [price_json(p) for p in prices], "place": place_json(place)})
