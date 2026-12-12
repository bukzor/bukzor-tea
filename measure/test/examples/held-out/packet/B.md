# Side B

## Pair 1

`calls.py`

```python
def usage(minutes: int) -> int:
    if minutes > 100:
        return 300
    else:
        return minutes * 3


def connection(zone: int) -> int:
    if zone > 1:
        return 50
    else:
        return 10


def charge(minutes: int, zone: int) -> int:
    return usage(minutes) + connection(zone)
```

## Pair 2

`chores.py`

```python
def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> str:
    degrees, title = prepare(fahrenheit, text)
    return f"{title} {degrees:.0f}C"


def ticker(fahrenheit: float, text: str) -> str:
    degrees, title = prepare(fahrenheit, text)
    return f"{degrees:.1f}C | {title}"


def headline(fahrenheit: float, text: str) -> str:
    degrees, title = prepare(fahrenheit, text)
    return f"{title} ({degrees:.0f} degrees)"
```

## Pair 3

`signs.py`

```python
def sign(n: int) -> str:
    if n < 0:
        return "negative"
    else:
        return "non-negative"


def parity(n: int) -> str:
    if n % 2 == 0:
        return "even"
    else:
        return "odd"


def describe(n: int) -> tuple[str, str]:
    return sign(n), parity(n)
```

## Pair 4

`orders.py`

```python
from dataclasses import dataclass


@dataclass
class Order:
    quantity: int
    distance: int


def packing(quantity: int) -> int:
    if quantity > 3:
        return 5
    else:
        return 2


def carriage(distance: int) -> int:
    if distance > 100:
        return 12
    else:
        return 4


def delivery(order: Order) -> int:
    return packing(order.quantity) + carriage(order.distance)
```

## Pair 5

`stay.py`

```python
def rate(guests: int) -> int:
    if guests > 2:
        return 200
    else:
        return 120


def billed(nights: int) -> int:
    if nights >= 7:
        return nights - 1
    else:
        return nights


def cost(nights: int, guests: int) -> int:
    return rate(guests) * billed(nights)
```

## Pair 6

`prices.py`

```python
VAT_RATE = 0.2


def tax(net: float) -> float:
    return net * VAT_RATE
```

## Pair 7

`tolls.py`

```python
def base(axles: int) -> int:
    if axles > 4:
        return 12
    elif axles > 2:
        return 8
    else:
        return 4


def adjusted(price: int, hour: int) -> int:
    if hour < 6:
        return price // 2
    elif hour >= 17:
        return price * 2
    else:
        return price


def toll(axles: int, hour: int) -> int:
    return adjusted(base(axles), hour)
```

## Pair 8

`tolls.py`

```python
def toll(axles: int, hour: int) -> int:
    if axles > 2:
        price = 8
    else:
        price = 4
    if hour < 6:
        price = price // 2
    return price
```
