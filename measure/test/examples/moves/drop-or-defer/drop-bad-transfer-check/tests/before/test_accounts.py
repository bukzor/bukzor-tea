import pytest
from pkg.accounts import Account, InsufficientFunds, pay_bill, send_gift, transfer, withdraw

# The same requirements are tested on both sides below (R1..R4).

MOVES = [pay_bill, withdraw, send_gift]


@pytest.mark.parametrize("move", MOVES)
def test_r1_a_move_takes_the_amount_from_the_first_and_gives_it_to_the_second(move):
    a, b = Account("ann", 100), Account("bob", 5)
    assert move(a, b, 30) is None
    assert (a.balance, b.balance) == (70, 35)


@pytest.mark.parametrize("move", MOVES)
def test_r2_a_move_of_the_whole_balance_succeeds(move):
    a, b = Account("ann", 100), Account("bob", 5)
    move(a, b, 100)
    assert (a.balance, b.balance) == (0, 105)


@pytest.mark.parametrize("move", MOVES)
def test_r3_a_move_over_the_balance_raises_and_changes_nothing(move):
    a, b = Account("ann", 100), Account("bob", 5)
    with pytest.raises(InsufficientFunds) as error:
        move(a, b, 101)
    assert error.value.args == ("ann", 101)
    assert (a.balance, b.balance) == (100, 5)


@pytest.mark.parametrize("move", MOVES)
def test_r4_a_move_of_nothing_changes_nothing_and_a_negative_one_goes_the_other_way(move):
    a, b = Account("ann", 100), Account("bob", 5)
    move(a, b, 0)
    assert (a.balance, b.balance) == (100, 5)
    move(a, b, -5)
    assert (a.balance, b.balance) == (105, 0)


def test_d1_transfer_makes_the_check_itself():
    a, b = Account("ann", 100), Account("bob", 5)
    transfer(a, b, 100)
    assert (a.balance, b.balance) == (0, 105)
    with pytest.raises(InsufficientFunds) as error:
        transfer(a, b, 1)
    assert error.value.args == ("ann", 1)
    assert (a.balance, b.balance) == (0, 105)
