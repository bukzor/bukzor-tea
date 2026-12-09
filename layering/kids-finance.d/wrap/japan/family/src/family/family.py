"""The composition root: wires the child and the parent, and performs the bank's requests."""

import toybank

from bkz.strict.bank import bank
from bkz.strict.child import child
from bkz.strict.money import money
from bkz.strict.parent import parent
from bkz.world.toybank import toybank as world


def save_birthday_money(the_bank: toybank.Bank) -> tuple[money.Amount, int]:
    """Sam's worth once Dad holds the birthday bill, and the balance once Dad banks it."""
    jars = child.Jars(spend=money.Coin.HUNDRED.value_of(), save=money.ZERO, give=money.Coin.TEN.value_of())
    note = parent.hold_for("Dad", "Sam", money.Bill.THOUSAND.value_of())
    worth = child.worth(jars, [child.interpret("Sam", note)])
    guardian = bank.Guardian("Dad")  # the family's to hand out, and the parent's to use
    account = world.perform_open(the_bank, parent.open_savings("Sam", 7, guardian))
    balance = world.perform_deposit(the_bank, parent.bank_held(note, account))
    return worth, balance


def main() -> None:
    worth, balance = save_birthday_money(toybank.Bank())
    print(f"Sam is worth {worth}; the bank holds {balance}")


if __name__ == "__main__":
    main()
