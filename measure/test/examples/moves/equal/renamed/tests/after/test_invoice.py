import dataclasses
import pytest
from pkg.invoice import Bill, Item, amount_due, gross, headline, item_cost, levy, rebate


# The side's interface, adapted: a line and an invoice from their fields, and each
# operation under this side's name for it.
def line(item, quantity, unit_price):
    return Item(item, quantity, unit_price)


def invoice(customer, lines, discount_percent):
    return Bill(customer, tuple(lines), discount_percent)


line_total = item_cost
subtotal = gross
discount = rebate
tax = levy
total = amount_due
summary = headline


# The same requirements are tested on both sides below (R1..R6).


def test_r1_a_lines_total_is_its_quantity_times_its_unit_price():
    assert line_total(line("pen", 3, 5)) == 15
    assert line_total(line("pen", 0, 5)) == 0
    assert line_total(line("pen", 3, 0)) == 0


def test_r2_the_subtotal_is_the_sum_of_the_lines_totals():
    assert subtotal(invoice("Ann", [line("pen", 3, 5), line("ink", 2, 100)], 10)) == 215
    assert subtotal(invoice("Ann", [line("pen", 3, 5)], 10)) == 15


def test_r2_the_subtotal_of_no_lines_is_zero():
    assert subtotal(invoice("Ann", [], 10)) == 0


@pytest.mark.parametrize(
    ("percent", "expected"), [(10, 21), (0, 0), (100, 215), (50, 107), (1, 2), (99, 212)]
)  # 215 at each percent, rounded down
def test_r3_the_discount_is_the_percent_of_the_subtotal_rounded_down(percent, expected):
    assert discount(invoice("Ann", [line("pen", 3, 5), line("ink", 2, 100)], percent)) == expected


@pytest.mark.parametrize(("amount", "expected"), [(100, 8), (194, 15), (99, 7), (12, 0), (0, 0), (1250, 100)])
def test_r4_the_tax_is_8_percent_rounded_down(amount, expected):
    assert tax(amount) == expected


@pytest.mark.parametrize(
    ("percent", "expected"), [(10, 209), (0, 232), (100, 0), (50, 116)]
)  # subtotal 215, less the discount, plus the tax of what is left
def test_r5_the_total_is_the_net_after_the_discount_plus_its_tax(percent, expected):
    assert total(invoice("Ann", [line("pen", 3, 5), line("ink", 2, 100)], percent)) == expected


def test_r5_the_total_of_no_lines_is_zero():
    assert total(invoice("Ann", [], 20)) == 0


def test_r6_the_summary_of_no_lines_owes_nothing():
    assert summary(invoice("Cy", [], 0)) == "Cy: nothing owed"


def test_r6_the_summary_of_one_line_says_one_line_and_the_total():
    assert summary(invoice("Bob", [line("x", 1, 100)], 0)) == "Bob: one line, 108 owed"


@pytest.mark.parametrize(
    ("count", "owed"), [(2, 216), (3, 324), (11, 1188)]
)  # each line 100, tax 8
def test_r6_the_summary_of_several_lines_says_how_many_and_the_total(count, owed):
    lines = [line("x", 1, 100) for _ in range(count)]
    assert summary(invoice("Dee", lines, 0)) == f"Dee: {count} lines, {owed} owed"


def test_r0_the_records_are_frozen():
    for record in (line("pen", 3, 5), invoice("Ann", [], 0)):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
