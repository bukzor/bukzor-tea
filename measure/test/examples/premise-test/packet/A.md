# Side A

## Pair 1

> This module is the whole codebase: no code outside it refers to it.

`gym.py`

```python
def tier(visits: int) -> int:
    if visits > 12:
        return 30
    else:
        return 18


def joining(months: int) -> int:
    if months <= 1:
        return 15
    else:
        return 0


def dues(visits: int, months: int) -> int:
    return tier(visits) + joining(months)
```

## Pair 2

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`lumber.py`

```python
def unit(length: int) -> int:
    if length > 8:
        return 9
    else:
        return 6


def counted(boards: int) -> int:
    if boards >= 12:
        return boards - 1
    else:
        return boards


def price(boards: int, length: int) -> int:
    return unit(length) * counted(boards)
```
