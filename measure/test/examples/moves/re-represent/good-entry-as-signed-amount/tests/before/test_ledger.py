import pytest

from pkg.ledger import Entry, balance, combine, describe, reverse


def debit(account: str, amount: int) -> Entry:
    return Entry(account, debit=amount, credit=0)


def credit(account: str, amount: int) -> Entry:
    return Entry(account, debit=0, credit=amount)


def net(entry: Entry) -> int:
    return entry.credit - entry.debit


def test_r1_balance_is_credits_less_debits_of_the_account():
    entries = [credit("cash", 100), debit("cash", 30), credit("rent", 999), debit("rent", 1)]
    assert balance(entries, "cash") == 70
    assert balance(entries, "rent") == 998
    assert balance(entries, "other") == 0


def test_r1_balance_may_be_negative_and_takes_any_iterable():
    assert balance(iter([debit("a", 5)]), "a") == -5
    assert balance((e for e in [credit("a", 2), credit("a", 3)]), "a") == 5
    assert balance([], "a") == 0


def test_r2_reverse_swaps_the_sides():
    assert describe(reverse(debit("a", 5))) == "a: credit 5"
    assert describe(reverse(credit("a", 5))) == "a: debit 5"
    assert describe(reverse(credit("a", 0))) == "a: nil"


def test_r3_combine_is_the_net_on_the_firsts_account():
    assert describe(combine(credit("a", 5), debit("b", 8))) == "a: debit 3"
    assert describe(combine(debit("a", 2), credit("b", 9))) == "a: credit 7"
    assert describe(combine(credit("a", 4), debit("a", 4))) == "a: nil"
    assert net(combine(credit("a", 4), credit("b", 6))) == 10
    assert net(combine(debit("a", 4), debit("b", 6))) == -10


def test_r4_describe():
    assert describe(debit("cash", 30)) == "cash: debit 30"
    assert describe(credit("cash", 100)) == "cash: credit 100"
    assert describe(credit("cash", 0)) == "cash: nil"
    assert describe(debit("cash", 1)) == "cash: debit 1"
    assert describe(credit("cash", 1)) == "cash: credit 1"


def test_differs_an_entry_that_is_negative_or_two_sided_cannot_be_made():
    with pytest.raises(AssertionError):
        Entry("a", debit=-1, credit=0)
    with pytest.raises(AssertionError):
        Entry("a", debit=0, credit=-1)
    with pytest.raises(AssertionError):
        Entry("a", debit=1, credit=1)
