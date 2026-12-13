from pkg.invoice import A, B, f, g, h, k, m, n

PENS = A("pen", 2, 150)
INK = A("ink", 1, 400)


def test_r1_line_total_is_quantity_times_unit_price():
    assert f(PENS) == 300
    assert f(A("free", 0, 999)) == 0


def test_r2_subtotal_sums_the_lines():
    assert g(B("Ada", (PENS, INK), 0)) == 700
    assert g(B("Ada", (PENS,), 50)) == 300


def test_r2_no_lines_subtotal_is_zero():
    assert g(B("Ada", (), 10)) == 0


def test_r3_discount_is_a_percentage_rounded_down():
    assert h(B("Ada", (PENS, INK), 10)) == 70
    assert h(B("Ada", (A("x", 1, 7),), 10)) == 0
    assert h(B("Ada", (A("x", 1, 19),), 10)) == 1
    assert h(B("Ada", (PENS,), 0)) == 0


def test_r4_tax_is_eight_percent_rounded_down():
    assert k(100) == 8
    assert k(630) == 50
    assert k(12) == 0
    assert k(13) == 1
    assert k(0) == 0


def test_r5_total_is_net_plus_tax_on_the_net():
    assert m(B("Ada", (PENS, INK), 10)) == 680
    assert m(B("Ada", (PENS,), 0)) == 324
    assert m(B("Ada", (), 10)) == 0


def test_r6_summary_with_no_lines():
    assert n(B("Ada", (), 0)) == "Ada: nothing owed"


def test_r6_summary_with_one_line():
    assert n(B("Ada", (PENS,), 0)) == "Ada: one line, 324 owed"


def test_r6_summary_with_several_lines():
    assert n(B("Ada", (PENS, INK), 10)) == "Ada: 2 lines, 680 owed"
