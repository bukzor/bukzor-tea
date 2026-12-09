"""Somebody else's bank, as its own library would be: in memory, and mutable."""

from typing import NewType

AccountNumber = NewType("AccountNumber", str)


class Refused(Exception):
    pass


class Bank:
    def __init__(self) -> None:
        self.balances: dict[AccountNumber, tuple[int, str]] = {}

    def open_account(self, holder: str, age: int, guardian: str | None = None) -> AccountNumber:
        if age < 18 and guardian is None:
            raise Refused(f"{holder} is a minor; a guardian must sign")
        number = AccountNumber(f"{len(self.balances) + 1:04}")
        self.balances[number] = (0, "")
        return number

    def deposit(self, account: AccountNumber, minor_units: int, currency: str) -> int:
        """The balance after the deposit, in minor units of the account's one currency."""
        balance, held = self.balances[account]
        if held not in ("", currency):
            raise Refused(f"account {account} holds {held}, not {currency}")
        self.balances[account] = (balance + minor_units, currency)
        return balance + minor_units
