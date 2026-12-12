# Side B

## Pair 1

> This module is the whole codebase: no code outside it refers to it.

`gym.py`

```python
def dues(visits: int, months: int) -> int:
    if visits > 12:
        tier = 30
    else:
        tier = 18
    if months <= 1:
        joining = 15
    else:
        joining = 0
    return tier + joining
```

## Pair 2

> This module is one part of a larger codebase: code not shown imports it and calls its functions.

`lumber.py`

```python
def price(boards: int, length: int) -> int:
    if length > 8:
        unit = 9
    else:
        unit = 6
    if boards >= 12:
        counted = boards - 1
    else:
        counted = boards
    return unit * counted
```
