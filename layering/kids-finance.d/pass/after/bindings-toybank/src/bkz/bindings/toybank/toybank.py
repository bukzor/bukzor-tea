"""toybank's face to strict code: its calls as requests, in its own terms."""

from dataclasses import dataclass

import toybank

AccountNumber = toybank.AccountNumber


@dataclass(frozen=True)
class OpenAccount:
    """Answered with an AccountNumber."""

    holder: str
    age: int
    guardian: str | None


@dataclass(frozen=True)
class Deposit:
    """Answered with the balance, in minor units."""

    account: AccountNumber
    minor_units: int
    currency: str


type Request = OpenAccount | Deposit
