from pkg.invoice import Invoice, Line, discount, line_total, subtotal, summary, tax, total

PENS = Line("pen", 2, 150)
INK = Line("ink", 1, 400)


def test_r1_line_total_is_quantity_times_unit_price():
    assert line_total(PENS) == 300
    assert line_total(Line("free", 0, 999)) == 0


def test_r2_subtotal_sums_the_lines():
    assert subtotal(Invoice("Ada", (PENS, INK), 0)) == 700
    assert subtotal(Invoice("Ada", (PENS,), 50)) == 300


def test_r2_no_lines_subtotal_is_zero():
    assert subtotal(Invoice("Ada", (), 10)) == 0


def test_r3_discount_is_a_percentage_rounded_down():
    assert discount(Invoice("Ada", (PENS, INK), 10)) == 70
    assert discount(Invoice("Ada", (Line("x", 1, 7),), 10)) == 0
    assert discount(Invoice("Ada", (Line("x", 1, 19),), 10)) == 1
    assert discount(Invoice("Ada", (PENS,), 0)) == 0


def test_r4_tax_is_eight_percent_rounded_down():
    assert tax(100) == 8
    assert tax(630) == 50
    assert tax(12) == 0
    assert tax(13) == 1
    assert tax(0) == 0


def test_r5_total_is_net_plus_tax_on_the_net():
    assert total(Invoice("Ada", (PENS, INK), 10)) == 680
    assert total(Invoice("Ada", (PENS,), 0)) == 324
    assert total(Invoice("Ada", (), 10)) == 0


def test_r6_summary_with_no_lines():
    assert summary(Invoice("Ada", (), 0)) == "Ada: nothing owed"


def test_r6_summary_with_one_line():
    assert summary(Invoice("Ada", (PENS,), 0)) == "Ada: one line, 324 owed"


def test_r6_summary_with_several_lines():
    assert summary(Invoice("Ada", (PENS, INK), 10)) == "Ada: 2 lines, 680 owed"
