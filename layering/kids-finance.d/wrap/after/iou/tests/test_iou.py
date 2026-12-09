from bkz.strict.iou import iou
from bkz.strict.money import money

FIVE_HUNDRED = money.Coin.FIVE_HUNDRED.value_of()


def test_part_of_a_note_is_still_owed():
    note = iou.write("Dad", "Sam", FIVE_HUNDRED)
    assert iou.repay(note, money.Coin.HUNDRED.value_of()) == iou.write("Dad", "Sam", money.Amount(400))


def test_a_paid_note_is_gone():
    assert iou.repay(iou.write("Dad", "Sam", FIVE_HUNDRED), FIVE_HUNDRED) is None
