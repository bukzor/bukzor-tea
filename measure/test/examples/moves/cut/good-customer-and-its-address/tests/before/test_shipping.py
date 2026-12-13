import dataclasses
import pytest
from pkg.shipping import Address, Customer, Warehouse, deliverable, shipping_label


# The side's interface, adapted: a customer from its name, email and address fields.
def customer(name, email, street, city, postcode):
    return Customer(name, email, street, city, postcode)


# The same requirements are tested on both sides below (R1..R6).


def test_r1_address_label_has_street_then_city_and_the_postcode_in_upper_case():
    assert Address("1 High St", "Leeds", "ls1 4ab").label() == "1 High St\nLeeds LS1 4AB"


def test_r2_address_in_zone_matches_the_upper_cased_postcode_against_each_prefix():
    address = Address("1 High St", "Leeds", "ls1 4ab")
    assert address.in_zone(("LS",))
    assert address.in_zone(("EC", "LS1"))
    assert not address.in_zone(("EC", "M"))


def test_r2_prefixes_are_compared_as_given_and_no_prefix_matches_nothing():
    address = Address("1 High St", "Leeds", "LS1 4AB")
    assert not address.in_zone(("ls",))
    assert not address.in_zone(())


def test_r3_a_warehouse_has_a_name_and_an_address():
    address = Address("2 Dock Rd", "Hull", "HU1 1AA")
    warehouse = Warehouse("North", address)
    assert warehouse.name == "North"
    assert warehouse.address == address


def test_r4_customer_greeting_names_the_customer():
    assert customer("Ann", "ann@example.com", "1 High St", "Leeds", "ls1 4ab").greeting() == "Dear Ann,"


def test_r4_customer_label_is_the_name_then_the_address_label():
    c = customer("Ann", "ann@example.com", "1 High St", "Leeds", "ls1 4ab")
    assert c.label() == "Ann\n1 High St\nLeeds LS1 4AB"


def test_r5_shipping_label_is_from_the_warehouse_then_to_the_customer():
    c = customer("Ann", "ann@example.com", "1 High St", "Leeds", "ls1 4ab")
    w = Warehouse("North", Address("2 Dock Rd", "Hull", "hu1 1aa"))
    assert shipping_label(c, w) == "From: North\n2 Dock Rd\nHull HU1 1AA\n\nTo: Ann\n1 High St\nLeeds LS1 4AB"


@pytest.mark.parametrize(
    ("customer_postcode", "warehouse_postcode", "expected"),
    [("LS1 4AB", "LS2 1XX", True), ("LS1 4AB", "HU1 1AA", False), ("HU1 1AA", "LS2 1XX", False), ("EC1", "HU1", False)],
)
def test_r6_deliverable_needs_both_postcodes_in_the_zones(customer_postcode, warehouse_postcode, expected):
    c = customer("Ann", "a@x", "1 High St", "Leeds", customer_postcode)
    w = Warehouse("North", Address("2 Dock Rd", "Hull", warehouse_postcode))
    assert deliverable(c, w, ("LS",)) is expected


def test_d1_customer_holds_the_address_fields_itself_and_has_its_own_in_zone():
    c = customer("Ann", "ann@example.com", "1 High St", "Leeds", "ls1 4ab")
    assert (c.street, c.city, c.postcode) == ("1 High St", "Leeds", "ls1 4ab")
    assert not hasattr(c, "address")
    assert c.in_zone(("LS",))
    assert not c.in_zone(("ls",))
    assert not c.in_zone(("EC",))
    assert not c.in_zone(())


def test_r0_the_records_are_frozen():
    for record in (Address("s", "c", "p"), Warehouse("w", Address("s", "c", "p")), customer("n", "e", "s", "c", "p")):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
