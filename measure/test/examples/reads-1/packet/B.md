# Side B

## Pair 1

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`kitchen.py`

```python
def portion(millilitres: int, name: str) -> tuple[int, str]:
    return (millilitres + 249) // 250, name.title() + ":"


def card(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{caption} {amount} cups"


def shelf(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{amount}c | {caption}"


def menu(millilitres: int, name: str) -> str:
    amount, caption = portion(millilitres, name)
    return f"{caption} ({amount} cups)"
```

## Pair 2

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`loans.py`

```python
__all__ = ["late_fee", "replacement", "penalty"]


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
def postage(grams: int, parcel: bool) -> int:
    if parcel:
        return 90 + grams * 3
    else:
        return 50 + grams * 2
```

## Pair 4

> This module is the whole codebase: no code outside it refers to it.

`kiln.py`

```python
def heat(load: int) -> int:
    if load > 40:
        return 300
    else:
        return 240


def soak(minutes: int) -> int:
    if minutes > 280:
        return minutes + 30
    else:
        return minutes + 15


def cool(minutes: int) -> int:
    if minutes > 320:
        return minutes + 60
    else:
        return minutes + 45


def finish(minutes: int) -> int:
    if minutes > 370:
        return minutes + 20
    else:
        return minutes + 10


def firing(load: int) -> int:
    return finish(cool(soak(heat(load))))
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
```

## Pair 6

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`sales.py`

```python
COMMISSION_RATE = 0.05


def commission(sale: float) -> float:
    return sale * COMMISSION_RATE
```
