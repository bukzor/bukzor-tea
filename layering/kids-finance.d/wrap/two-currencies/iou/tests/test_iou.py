from bkz.strict.iou import iou
from bkz.strict.money import money

FIVE = money.Bill.FIVE.value_of()


def test_part_of_a_note_is_still_owed():
    note = iou.write("Dad", "Sam", FIVE)
    assert iou.repay(note, money.Bill.ONE.value_of()) == iou.write("Dad", "Sam", money.Amount(400, money.USD))


def test_a_paid_note_is_gone():
    assert iou.repay(iou.write("Dad", "Sam", FIVE), FIVE) is None
