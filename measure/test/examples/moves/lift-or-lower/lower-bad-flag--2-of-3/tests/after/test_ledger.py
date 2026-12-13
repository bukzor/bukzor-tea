import pytest

from pkg.ledger import audit, balance, spendable, statement


def test_r1_spendable_is_the_net_floored_at_zero():
    assert spendable(10, 3) == 7
    assert spendable(3, 3) == 0
    assert spendable(3, 10) == 0


def test_r2_statement_shows_the_floored_net():
    assert statement(10, 3) == "balance: 7"
    assert statement(3, 10) == "balance: 0"
    assert statement(0, 0) == "balance: 0"


def test_r3_audit_shows_the_net_itself():
    assert audit(10, 3) == "net: 7"
    assert audit(3, 10) == "net: -7"
    assert audit(4, 4) == "net: 0"


def test_differs_balance_floors_only_when_told_to():
    assert balance(10, 3, floor=True) == 7
    assert balance(10, 3, floor=False) == 7
    assert balance(3, 10, floor=True) == 0
    assert balance(3, 10, floor=False) == -7


def test_differs_balance_needs_the_floor_argument():
    with pytest.raises(TypeError):
        balance(3, 10)  # type: ignore[call-arg]
