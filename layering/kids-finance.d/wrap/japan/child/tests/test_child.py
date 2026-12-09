import pytest

from bkz.strict.child import child
from bkz.strict.iou import iou
from bkz.strict.money import money
from bkz.strict.store import store

HUNDRED = money.Coin.HUNDRED.value_of()
JARS = child.Jars(spend=HUNDRED, save=money.Coin.FIVE_HUNDRED.value_of(), give=money.Coin.TEN.value_of())


def test_a_note_is_a_claim_to_one_side_and_a_debt_to_the_other():
    note = iou.write("Dad", "Sam", HUNDRED)
    assert child.interpret("Sam", note) == child.Claim("Dad", HUNDRED)
    assert child.interpret("Dad", note) == child.Debt("Sam", HUNDRED)


def test_buying_draws_on_the_spend_jar_alone():
    gum = store.item("gum", money.Amount(75))
    assert child.buy(JARS, gum, HUNDRED) == child.Jars(money.Amount(25), JARS.save, JARS.give)
    with pytest.raises(ValueError, match="spend jar"):
        child.buy(JARS, gum, money.Coin.FIVE_HUNDRED.value_of())


def test_what_i_owe_is_not_savings():
    held = [child.Claim("Dad", HUNDRED), child.Debt("Ana", HUNDRED)]
    assert child.worth(JARS, held) == money.Amount(610)
