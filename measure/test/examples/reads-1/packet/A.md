# Side A

## Pair 1

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`kitchen.py`

```python
def cups(millilitres: int) -> int:
    return (millilitres + 249) // 250


def heading(name: str) -> str:
    return name.title() + ":"


def card(millilitres: int, name: str) -> str:
    return f"{heading(name)} {cups(millilitres)} cups"


def shelf(millilitres: int, name: str) -> str:
    return f"{cups(millilitres)}c | {heading(name)}"


def menu(millilitres: int, name: str) -> str:
    return f"{heading(name)} ({cups(millilitres)} cups)"
```

## Pair 2

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`loans.py`

```python
__all__ = ["penalty"]


def late_fee(days: int) -> float:
    if days > 14:
        return 2.5
    else:
        return 0.5


def replacement(pages: int) -> float:
    if pages > 300:
        return 20.0
    else:
        return 12.0


def penalty(days: int, pages: int) -> float:
    return late_fee(days) + replacement(pages)
```

## Pair 3

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`postage.py`

```python
def letter(grams: int) -> int:
    return 50 + grams * 2


def parcel(grams: int) -> int:
    return 90 + grams * 3
```

## Pair 4

> This module is the whole codebase: no code outside it refers to it.

`kiln.py`

```python
def firing(load: int) -> int:
    if load > 40:
        heat = 300
    else:
        heat = 240
    if heat > 280:
        soak = heat + 30
    else:
        soak = heat + 15
    if soak > 320:
        cool = soak + 60
    else:
        cool = soak + 45
    if cool > 370:
        return cool + 20
    else:
        return cool + 10
```

## Pair 5

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`greenhouse.py`

```python
def water(celsius: float) -> float:
    if celsius > 25:
        return 3.0
    else:
        return 1.5


def light(month: int) -> int:
    if month > 10:
        return 14
    elif month > 4:
        return 0
    else:
        return 6


def schedule(celsius: float, month: int) -> str:
    return f"{water(celsius)} L, {light(month)} h"
```

## Pair 6

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`sales.py`

```python
def commission(sale: float) -> float:
    return sale * 0.05
```
