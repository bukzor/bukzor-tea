# Pairs to judge

## Pair 1

A: worse, mixes clearly-separable concerns

```python
def postage(weight: int, days: int) -> int:
    if weight > 2000:
        rate = 12
    elif weight > 500:
        rate = 7
    else:
        rate = 4
    if days <= 1:
        fee = 9
    elif days <= 3:
        fee = 5
    else:
        fee = 0
    return rate + fee
```

B: much better factored

```python
def rate(weight: int) -> int:
    if weight > 2000:
        return 12
    elif weight > 500:
        return 7
    else:
        return 4


def fee(days: int) -> int:
    if days <= 1:
        return 9
    elif days <= 3:
        return 5
    else:
        return 0


def postage(weight: int, days: int) -> int:
    return rate(weight) + fee(days)
```

> A simpler, B simpler, or equal; and was it plain?

B simpler, it seemed obvious to me.

## Pair 2

A:

```python
def balance(credits: int, debits: int) -> int:
    return credits - debits


def spendable(credits: int, debits: int) -> int:
    amount = balance(credits, debits)
    if amount < 0:
        amount = 0
    return amount


def statement(credits: int, debits: int) -> str:
    amount = balance(credits, debits)
    if amount < 0:
        amount = 0
    return f"balance: {amount}"


def audit(credits: int, debits: int) -> str:
    return f"net: {balance(credits, debits)}"
```

B:

```python
def balance(credits: int, debits: int, floor: bool) -> int:
    amount = credits - debits
    if floor and amount < 0:
        amount = 0
    return amount


def spendable(credits: int, debits: int) -> int:
    return balance(credits, debits, floor=True)


def statement(credits: int, debits: int) -> str:
    return f"balance: {balance(credits, debits, floor=True)}"


def audit(credits: int, debits: int) -> str:
    return f"net: {balance(credits, debits, floor=False)}"
```

> A simpler, B simpler, or equal; and was it plain?

I think they're roughly equal, but A comes out ahead. It's not entirely obvious.
The `floor` scattered everywhere is gross, and conflating that concern into `balance` just feels wrong.

If we took A then wrote "statement" in terms of `balance`, as `audit` is, it
would dominate both.

## Pair 3

A: looks fine

```python
def rate(weight: int) -> int:
    if weight > 500:
        return 7
    else:
        return 4


def fee(days: int) -> int:
    if days <= 1:
        return 9
    else:
        return 0


def postage(weight: int, days: int) -> int:
    return rate(weight) + fee(days)
```

B: oof

```python
def postage(weight: int, days: int) -> int:
    if weight > 500:
        rate = 7
    else:
        rate = 4
    if days <= 1:
        fee = 9
    else:
        fee = 0
    return rate + fee
```

> A simpler, B simpler, or equal; and was it plain?

A simpler, plainly.

## Pair 4

A: I'd often rather see a frozen-dataclass for the tuple with obviously-meaningful
parts. It's not clear from this example that it would repay itself in simplicity
however.

On second look, the usages make this clear that it's two expression cosplaying a
tuple function. I'd ask author to inline the two expression, remove `prepare`
entirely.

```python
def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"


def forecast(fahrenheit: float) -> str:
    degrees, _ = prepare(fahrenheit, "")
    return f"{degrees:.0f} degrees"


def alarm(room: str) -> str:
    _, loud = prepare(0.0, f"fire in the {room}")
    return loud
```

B: Unless there's other usages, i'd ask author to inline these expressions.

```python
def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"


def forecast(fahrenheit: float) -> str:
    return f"{celsius(fahrenheit):.0f} degrees"


def alarm(room: str) -> str:
    return shout(f"fire in the {room}")
```

> A simpler, B simpler, or equal; and was it plain?

B simpler, narrowly but plainly.

## Pair 5

A: I like it, I think.

```python
def at_least_zero(amount: int) -> int:
    return amount if amount > 0 else 0


def refund(paid: int, price: int) -> int:
    return at_least_zero(paid - price)


def shortfall(stock: int, ordered: int) -> int:
    return at_least_zero(ordered - stock)


def days_late(due: int, done: int) -> int:
    return at_least_zero(done - due)


def overdraft(balance: int) -> int:
    return at_least_zero(-balance)
```

B: No, worse.

```python
def refund(paid: int, price: int) -> int:
    change = paid - price
    return change if change > 0 else 0


def shortfall(stock: int, ordered: int) -> int:
    missing = ordered - stock
    return missing if missing > 0 else 0


def days_late(due: int, done: int) -> int:
    late = done - due
    return late if late > 0 else 0


def overdraft(balance: int) -> int:
    debt = -balance
    return debt if debt > 0 else 0
```

> A simpler, B simpler, or equal; and was it plain?

A simpler, plainly.

## Pair 6

A:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def label(order: Order) -> str:
    return f"{order.quantity} x {order.item}"
```

B:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def label(order) -> str:
    return f"{order.quantity} x {order.item}"
```

> A simpler, B simpler, or equal; and was it plain?

I'd personally call A "simpler", since there's much less to consider.
To me, it's plainly true. Although it was a bit hard to spot the difference :)

## Pair 7

A:

```python
def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"
```

B:

```python
def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"
```

> A simpler, B simpler, or equal; and was it plain?

B simpler, plainly.
Separation of separable concerns always simplifies, I suspect.

This reminds me of the complexity talk by Rich Hickey where he proposes
simplicity is to simplify as complexity is to complect ("Simple Made Easy" 2011).

## Pair 8

A:

```python
def at_least_zero(amount: int) -> int:
    return amount if amount > 0 else 0


def refund(paid: int, price: int) -> int:
    return at_least_zero(paid - price)


def shortfall(stock: int, ordered: int) -> int:
    return at_least_zero(ordered - stock)
```

B:

```python
def refund(paid: int, price: int) -> int:
    change = paid - price
    return change if change > 0 else 0


def shortfall(stock: int, ordered: int) -> int:
    missing = ordered - stock
    return missing if missing > 0 else 0
```

> A simpler, B simpler, or equal; and was it plain?

Ah, I think it might be a tie. KISS and "rule of three" might argue for B. I'd
probably write A automatically. It's unclear. A third `if, else 0` (or one less) would break
the tie, plainly.

## Pair 9

A:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def is_bulk(order) -> bool:
    return order.quantity > 100
```

B:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    item: str
    quantity: int


def is_bulk(order: Order) -> bool:
    return order.quantity > 100
```

> A simpler, B simpler, or equal; and was it plain?

This seems like the same question again? Adding the type simplifies usage,
reading, reasoning.

B simpler, plainly.

## Pair 10

A:

```python
def postage(weight: int, days: int) -> int:
    if weight > 500:
        rate = 7
    else:
        rate = 4
    if days <= 1:
        fee = 9
    elif days <= 3:
        fee = 5
    else:
        fee = 0
    return rate + fee
```

B:

```python
def rate(weight: int) -> int:
    if weight > 500:
        return 7
    else:
        return 4


def fee(days: int) -> int:
    if days <= 1:
        return 9
    elif days <= 3:
        return 5
    else:
        return 0


def postage(weight: int, days: int) -> int:
    return rate(weight) + fee(days)
```

> A simpler, B simpler, or equal; and was it plain?

B simpler, plainly.

I don't see a material differnce from "Pair 1", here.

## Pair 11

A:

```python
def prepare(fahrenheit: float, text: str) -> tuple[float, str]:
    return (fahrenheit - 32) * 5 / 9, text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> tuple[float, str]:
    return prepare(fahrenheit, text)
```

B:

```python
def celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def shout(text: str) -> str:
    return text.upper() + "!"


def bulletin(fahrenheit: float, text: str) -> tuple[float, str]:
    return celsius(fahrenheit), shout(text)
```

> A simpler, B simpler, or equal; and was it plain?

Same commentary as "Pair 4". Am I missing something?

B simpler, plainly.

## Pair 12

A:

```python
def half(amount: int) -> int:
    return amount // 2


def tenth(amount: int) -> int:
    return amount // 10


def deposit(price: int) -> int:
    return half(price)


def tip(bill: int) -> int:
    return tenth(bill)
```

B:

```python
def share(amount: int, parts: int) -> int:
    return amount // parts


def deposit(price: int) -> int:
    return share(price, 2)


def tip(bill: int) -> int:
    return share(bill, 10)
```

> A simpler, B simpler, or equal; and was it plain?

I think it's roughly a tie. Unclear.

But if this is truly the whole program, inlining the expression would dominate
both.
