import pytest

from pkg.fields import split
from pkg.records import Address, Order, Person, address, order, person


def test_r1_each_record_reads_its_fields():
    assert person("Ada,36") == Person("Ada", 36)
    assert address("1 High St,Leeds,LS1") == Address("1 High St", "Leeds", "LS1")
    assert order("pen,12") == Order("pen", 12)


def test_r2_whitespace_around_fields_is_dropped():
    assert person(" Ada , 36 ") == Person("Ada", 36)
    assert address("\t1 High St ,  Leeds\t, LS1 ") == Address("1 High St", "Leeds", "LS1")
    assert order("  pen  ,\t12\t") == Order("pen", 12)


def test_r2_spaces_inside_a_field_are_kept():
    assert address("1 High St, New York, LS1").city == "New York"


@pytest.mark.parametrize("line", ["Ada", "Ada,36,extra", ""])
def test_r3_person_with_wrong_field_count_raises(line: str):
    with pytest.raises(ValueError):
        person(line)


def test_r3_address_and_order_with_wrong_field_count_raise():
    for line in ["a,b", "a,b,c,d"]:
        with pytest.raises(ValueError):
            address(line)
    for line in ["pen", "pen,1,2"]:
        with pytest.raises(ValueError):
            order(line)


def test_r4_non_integer_numbers_raise():
    with pytest.raises(ValueError):
        person("Ada,old")
    with pytest.raises(ValueError):
        order("pen,1.5")
    with pytest.raises(ValueError):
        order("pen,")


def test_r5_split_gives_one_field_more_than_commas():
    assert split("a,b,c") == ["a", "b", "c"]
    assert split("a") == ["a"]
    assert split("") == [""]
    assert split("a,,c") == ["a", "", "c"]


def test_differs_split_drops_whitespace_around_fields():
    assert split(" a , b ") == ["a", "b"]
