import pytest

from bkz.strict.child import child
from bkz.strict.iou import iou
from bkz.strict.money import money
from bkz.strict.store import store

DOLLAR = money.Bill.ONE.value_of()
JARS = child.Jars(spend=DOLLAR, save=money.Bill.FIVE.value_of(), give=money.Coin.QUARTER.value_of())


def test_a_note_is_a_claim_to_one_side_and_a_debt_to_the_other():
    note = iou.write("Dad", "Sam", DOLLAR)
    assert child.interpret("Sam", note) == child.Claim("Dad", DOLLAR)
    assert child.interpret("Dad", note) == child.Debt("Sam", DOLLAR)


def test_buying_draws_on_the_spend_jar_alone():
    gum = store.item("gum", money.Amount(75))
    assert child.buy(JARS, gum, DOLLAR) == child.Jars(money.Amount(25), JARS.save, JARS.give)
    with pytest.raises(ValueError, match="spend jar"):
        child.buy(JARS, gum, money.Bill.FIVE.value_of())


def test_what_i_owe_is_not_savings():
    held = [child.Claim("Dad", DOLLAR), child.Debt("Ana", DOLLAR)]
    assert child.worth(JARS, held) == money.Amount(625)
