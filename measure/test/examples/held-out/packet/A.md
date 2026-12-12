# Side A

## Pair 1

`calls.py`

```python
def usage(minutes: int) -> int:
    if minutes > 100:
        return 300
    else:
        return minutes * 3


def with_connection(amount: int, zone: int) -> int:
    if zone > 1:
        return amount + 50
    else:
        return amount + 10


def charge(minutes: int, zone: int) -> int:
    return with_connection(usage(minutes), zone)
```

## Pair 2

`chores.py`

```python
def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> str:
    return f"{shout(text)} {celsius(fahrenheit):.0f}C"


def ticker(fahrenheit: float, text: str) -> str:
    return f"{celsius(fahrenheit):.1f}C | {shout(text)}"


def headline(fahrenheit: float, text: str) -> str:
    return f"{shout(text)} ({celsius(fahrenheit):.0f} degrees)"
```

## Pair 3

`signs.py`

```python
def describe(n: int) -> tuple[str, str]:
    if n < 0:
        sign = "negative"
    else:
        sign = "non-negative"
    if n % 2 == 0:
        parity = "even"
    else:
        parity = "odd"
    return sign, parity
```

## Pair 4

`orders.py`

```python
from dataclasses import dataclass


@dataclass
class Order:
    quantity: int
    distance: int


def delivery(order: Order) -> int:
    if order.quantity > 3:
        packing = 5
    else:
        packing = 2
    if order.distance > 100:
        carriage = 12
    else:
        carriage = 4
    return packing + carriage
```

## Pair 5

`stay.py`

```python
def cost(nights: int, guests: int) -> int:
    if guests > 2:
        rate = 200
    else:
        rate = 120
    if nights >= 7:
        billed = nights - 1
    else:
        billed = nights
    return rate * billed
```

## Pair 6

`prices.py`

```python
def tax(net: float) -> float:
    return net * 0.2
```

## Pair 7

`tolls.py`

```python
def toll(axles: int, hour: int) -> int:
    if axles > 4:
        price = 12
    elif axles > 2:
        price = 8
    else:
        price = 4
    if hour < 6:
        price = price // 2
    elif hour >= 17:
        price = price * 2
    return price
```

## Pair 8

`tolls.py`

```python
def base(axles: int) -> int:
    if axles > 2:
        return 8
    else:
        return 4


def adjusted(price: int, hour: int) -> int:
    if hour < 6:
        return price // 2
    else:
        return price


def toll(axles: int, hour: int) -> int:
    return adjusted(base(axles), hour)
```
