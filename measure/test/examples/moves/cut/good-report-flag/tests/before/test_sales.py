import dataclasses

import pytest
from pkg.sales import Sale, console, dashboard, report

# The same requirements are tested on both sides below (R1..R3).

SALES = [Sale("north", 10), Sale("south", 5)]
HTML = (
    "<table>\n"
    "<tr><td>north</td><td>10</td></tr>\n"
    "<tr><td>south</td><td>5</td></tr>\n"
    "<tr><th>Total</th><th>15</th></tr></table>"
)
TEXT = (
    "Region      Amount\n"
    "north           10\n"
    "south            5\n"
    "Total           15"
)


def test_r1_dashboard_is_the_html_table():
    assert dashboard(SALES) == HTML


def test_r1_dashboard_takes_any_sequence_in_order():
    assert dashboard(tuple(reversed(SALES))).splitlines()[1:3] == [
        "<tr><td>south</td><td>5</td></tr>",
        "<tr><td>north</td><td>10</td></tr>",
    ]


def test_r2_console_is_the_padded_text_table():
    assert console(SALES) == TEXT


def test_r2_a_long_region_is_not_cut():
    assert console([Sale("a-very-long-region", 1)]).splitlines()[1] == "a-very-long-region       1"


def test_r3_with_no_sales_each_report_is_its_header_and_total():
    assert dashboard([]) == "<table>\n<tr><th>Total</th><th>0</th></tr></table>"
    assert console([]) == "Region      Amount\nTotal            0"



def test_d1_report_is_the_dashboard_or_the_console_by_its_flag():
    assert report(SALES, html=True) == dashboard(SALES)
    assert report(SALES, html=False) == console(SALES)
    assert report(SALES, True) == HTML
    assert report(SALES, False) == TEXT


def test_r0_the_records_are_frozen():
    for record in (Sale("north", 1),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
