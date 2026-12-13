"""Tests of spec.md, through the side's API (the same on both sides)."""

from datetime import date, datetime

import pytest

from pkg.clay import body, fired_size, maturity_celsius
from pkg.firing import firing
from pkg.history import Fired, average_minutes, element_hours, last_fired, service_due
from pkg.kilns import choose, litres_needed
from pkg.loads import load
from pkg.schedule import plan


def row(name, clay, grams, mm, glazed=""):
    return {
        "name": name,
        "clay": clay,
        "grams": str(grams),
        "mm": str(mm),
        "glazed": glazed,
    }


MUG = [row("mug", "Stoneware", 400, 6, "y")]
VASES = [row("vase", "porcelain", 11_000, 12), row("urn", "porcelain", 11_000, 8)]


def steps(rows):
    return [(s.name, s.celsius, s.minutes) for s in firing(load(rows))]


def test_C1_C2_C3_clay():
    assert maturity_celsius(body(" RAKU ")) == 1137
    assert maturity_celsius(body("porcelain")) == 1285
    assert fired_size(body("stoneware"), 100) == 88.0
    with pytest.raises(ValueError):
        body("terracotta")


def test_L1_L2_loads():
    vases = load(VASES)
    assert (vases.grams, vases.thickest_mm, vases.glazed) == (22_000, 12.0, False)
    assert load(MUG).glazed and load(MUG).hottest.name == "stoneware"
    with pytest.raises(ValueError):
        load([row("bowl", "raku", 300, 5), row("cup", "porcelain", 300, 5)])
    with pytest.raises(ValueError):
        load([row("bowl", "raku", 0, 5)])


def test_F1_to_F5_a_light_thin_glazed_load():
    assert steps(MUG) == [
        ("candle", 90, 60),
        ("bisque", 600, 204),
        ("top", 1222, 249),
        ("soak", 1222, 10),
        ("cool", 1000, 89),
    ]


def test_F1_to_F5_a_heavy_thick_unglazed_load():
    assert steps(VASES) == [
        ("candle", 90, 60),
        ("bisque", 600, 306),
        ("top", 1285, 206),
        ("soak", 1285, 10),
        ("cool", 1000, 57),
    ]


def test_L3_thick_and_heavy_are_strictly_above():
    edge = [row("slab", "stoneware", 20_000, 12)]
    assert steps(edge)[0][2] == 60 and steps(edge)[1][2] == 204
    thick = [row("slab", "stoneware", 2_000, 12.5)]
    assert steps(thick)[0][2] == 120 and steps(thick)[3][2] == 20


def test_K1_K2_kilns():
    assert litres_needed(load(MUG)) == 1
    assert choose(load(MUG)).name == "test"
    assert choose(load(VASES)).name == "studio"
    with pytest.raises(ValueError):
        choose(load([row("wall", "porcelain", 40_000, 9)]))


def test_S1_S2_S3_plan():
    sheet = plan(load(MUG), datetime(2026, 12, 14, 8, 0))
    assert sheet["program"][0] == "Seg 1: candle to 90 C over 60 min"
    assert sheet["program"][4] == "Seg 5: cool to 1000 C over 89 min"
    assert (sheet["kiln"], sheet["duration"], sheet["done"]) == (
        "test",
        "10:12",
        "Mon 18:12",
    )
    assert sheet["cost_pence"] == 351


def test_H1_to_H4_history():
    log = [
        Fired("test", date(2026, 3, 1), 600, 1222),
        Fired("test", date(2026, 1, 5), 300, 900),
        Fired("big", date(2026, 2, 1), 700, 1186),
    ]
    assert last_fired(log, "test") == date(2026, 3, 1)
    assert last_fired(log, "studio") is None
    assert element_hours(log, "test") == 25.0
    assert average_minutes(log, "test") == 450
    assert not service_due(log, "test")
    assert service_due([Fired("big", date(2026, 1, 1), 9_000, 1200)], "big")
    with pytest.raises(ValueError):
        average_minutes(log, "studio")
