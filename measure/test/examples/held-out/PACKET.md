# Pairs to judge

## Pair 1

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?

## Pair 2

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?

## Pair 3

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?

## Pair 4

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?

## Pair 5

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?

## Pair 6

A:

```python
def tax(net: float) -> float:
    return net * 0.2
```

B:

```python
VAT_RATE = 0.2


def tax(net: float) -> float:
    return net * VAT_RATE
```

> A simpler, B simpler, or equal; and was it plain?

## Pair 7

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?

## Pair 8

A:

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

B:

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

> A simpler, B simpler, or equal; and was it plain?
