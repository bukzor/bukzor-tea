from dataclasses import dataclass


class InsufficientFunds(Exception):
    pass


@dataclass
class Account:
    owner: str
    balance: int


def transfer(source: Account, target: Account, amount: int) -> None:
    if amount > source.balance:
        raise InsufficientFunds(source.owner, amount)
    source.balance -= amount
    target.balance += amount


def pay_bill(account: Account, biller: Account, amount: int) -> None:
    transfer(account, biller, amount)


def withdraw(account: Account, cash: Account, amount: int) -> None:
    transfer(account, cash, amount)


def send_gift(giver: Account, receiver: Account, amount: int) -> None:
    transfer(giver, receiver, amount)
