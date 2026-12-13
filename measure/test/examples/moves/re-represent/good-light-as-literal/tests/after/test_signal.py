from pkg.signal import advance, describe, may_go


def test_r1_lights_advance_in_a_cycle():
    assert advance("red") == "green"
    assert advance("green") == "yellow"
    assert advance("yellow") == "red"


def test_r2_only_green_may_go():
    assert may_go("green")
    assert not may_go("red")
    assert not may_go("yellow")


def test_r3_describe():
    assert describe("red") == "stop"
    assert describe("yellow") == "slow down"
    assert describe("green") == "go"


def test_differs_an_unknown_string_is_not_an_error():
    assert advance("blue") == "red"  # type: ignore[arg-type]
    assert not may_go("blue")  # type: ignore[arg-type]
    assert describe("blue") == "go"  # type: ignore[arg-type]
