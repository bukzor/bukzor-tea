import json

from pkg.encode import encode, rounded
from pkg.leaves import Place, Price, place_json, price_json, shop_json

HOME = Place("Home", 12.3456, -7.0)


def test_r1_shop_is_json_of_prices_and_place():
    text = shop_json([Price(1.23, 0.1), Price(4.5, 0.25)], HOME)
    assert json.loads(text) == {
        "prices": [{"usd": 1.23, "tax": 0.1}, {"usd": 4.5, "tax": 0.25}],
        "place": {"name": "Home", "lat": 12.3456, "lon": -7.0},
    }
    assert text == json.dumps(json.loads(text))


def test_r1_no_prices_is_an_empty_list():
    assert json.loads(shop_json([], HOME))["prices"] == []


def test_r2_money_is_rounded_to_cents():
    text = shop_json([Price(1.234, 0.0789)], HOME)
    assert '"usd": 1.23,' in text
    assert '"tax": 0.08}' in text


def test_r3_place_is_not_rounded():
    text = shop_json([], Place("Far", 1.23456789, 2.98765432))
    assert '"lat": 1.23456789' in text
    assert '"lon": 2.98765432' in text


def test_r4_plain_values_encode_as_json():
    value = {"a": [1, None, True, "s", 1.5], "b": {"c": "d"}}
    assert encode(value) == json.dumps(value)
    assert encode([]) == "[]"
    assert encode(None) == "null"


def test_r5_place_leaf():
    assert place_json(HOME) == {"name": "Home", "lat": 12.3456, "lon": -7.0}


def test_differs_the_price_leaf_does_not_round():
    assert price_json(Price(1.234, 0.0789)) == {"usd": 1.234, "tax": 0.0789}


def test_differs_encode_rounds_floats_under_money_keys():
    assert encode({"usd": 1.234}) == '{"usd": 1.23}'
    assert encode({"usd": 1.234, "lat": 1.234, "tax": 3}) == '{"usd": 1.23, "lat": 1.234, "tax": 3}'


def test_differs_rounding_reaches_any_depth_and_lists_under_money_keys():
    assert rounded({"a": [{"usd": 1.234}], "usd": [1.234, 2.5678]}) == {"a": [{"usd": 1.23}], "usd": [1.23, 2.57]}


def test_differs_rounding_leaves_other_keys_and_top_level_floats_alone():
    assert rounded(1.234) == 1.234
    assert rounded([1.234]) == [1.234]
    assert rounded({"price": 1.234}) == {"price": 1.234}
