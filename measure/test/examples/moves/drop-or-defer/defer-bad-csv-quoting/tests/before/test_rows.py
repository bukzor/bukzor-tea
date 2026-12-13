import dataclasses
import pytest
from pkg.rows import Contact, Note, Order, contact_row, note_row, order_row, row

# The same requirements are tested on both sides below (R1..R5).

QUOTING = [
    ("plain", "plain"),
    ("next box", "next box"),
    ("", ""),
    ("a,b", '"a,b"'),
    ('say "hi"', '"say ""hi"""'),
    ("two\nlines", '"two\nlines"'),
    ('a,"b"\n', '"a,""b""\n"'),
    ("o'neil", "o'neil"),
]


def test_r1_row_joins_fields_with_commas():
    assert row(["a", "b", "c"]) == "a,b,c"
    assert row(["a"]) == "a"
    assert row([]) == ""
    assert row(["", ""]) == ","


@pytest.mark.parametrize(("name", "quoted"), QUOTING)
def test_r2_contact_row_quotes_the_name(name, quoted):
    assert contact_row(Contact(name, "a@x.com")) == f"{quoted},a@x.com"


@pytest.mark.parametrize(("text", "quoted"), QUOTING)
def test_r3_note_row_quotes_the_author_and_the_text(text, quoted):
    assert note_row(Note(text, "t")) == f"{quoted},t"
    assert note_row(Note("a", text)) == f"a,{quoted}"


def test_r4_order_row_is_the_sku_and_the_quantity():
    assert order_row(Order("A-1", 3)) == "A-1,3"
    assert order_row(Order("A-1", 0)) == "A-1,0"
    assert order_row(Order("A-1", -12)) == "A-1,-12"


def test_d1_row_quotes_each_field():
    assert row(["a,b", 'x"y', "plain"]) == '"a,b","x""y",plain'


def test_d1_a_contacts_email_and_an_orders_sku_are_quoted_too():
    assert contact_row(Contact("n", "a,b@x.com")) == 'n,"a,b@x.com"'
    assert order_row(Order("A,1", 3)) == '"A,1",3'


def test_r0_the_records_are_frozen():
    for record in (Contact("a", "b"), Note("a", "b"), Order("a", 1)):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
