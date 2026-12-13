import dataclasses
import pkg.names as names
import pytest
from pkg.names import Profile, check, check_display_name, check_tag, check_username, profile

# The same requirements are tested on both sides below (R1..R4).

@pytest.mark.parametrize("name", ["abc", "a1b2", "x" * 20, "123abc", "9a9"])
def test_r1_a_valid_username_is_returned_unchanged(name):
    assert check_username(name) == name


@pytest.mark.parametrize(
    "name", ["ab", "x" * 21, "", "Abc", "abC", "a-b", "a b", "a_b", "123", "abc\n", "abéc" + "!"]
)
def test_r1_an_invalid_username_raises(name):
    with pytest.raises(ValueError):
        check_username(name)


@pytest.mark.parametrize(
    ("name", "expected"), [("Ann", "Ann"), ("  Ann Lee  ", "Ann Lee"), ("\tx\n", "x"), ("y" * 50, "y" * 50), (" é ", "é")]
)
def test_r2_a_valid_display_name_is_returned_stripped(name, expected):
    assert check_display_name(name) == expected


@pytest.mark.parametrize("name", ["", "   ", "y" * 51, " " + "y" * 51 + " ", "a\tb", "a\nb", "a\x00b"])
def test_r2_an_invalid_display_name_raises(name):
    with pytest.raises(ValueError):
        check_display_name(name)


def test_r2_a_display_name_of_exactly_the_limit_after_stripping_is_valid():
    assert check_display_name("  " + "y" * 50 + "  ") == "y" * 50


@pytest.mark.parametrize("tag", ["a", "a-b", "1-a", "a-1", "x" * 20, "a--b", "-a-", "a1-b2"])
def test_r3_a_valid_tag_is_returned_unchanged(tag):
    assert check_tag(tag) == tag


@pytest.mark.parametrize("tag", ["", "x" * 21, "A", "a-B", "-", "---", "1-2", "a b", "a_b", "a-b\n"])
def test_r3_an_invalid_tag_raises(tag):
    with pytest.raises(ValueError):
        check_tag(tag)


def test_r4_profile_is_the_three_checked_parts_with_the_tags_as_a_tuple():
    p = profile("annlee", "  Ann Lee ", ["a", "b-c"])
    assert p == Profile("annlee", "Ann Lee", ("a", "b-c"))
    assert isinstance(p.tags, tuple)


def test_r4_profile_with_no_tags_has_an_empty_tuple():
    assert profile("annlee", "Ann", []).tags == ()


@pytest.mark.parametrize(
    "args", [("An", "Ann", []), ("annlee", "", []), ("annlee", "Ann", ["ok", "Bad"]), ("annlee", "Ann", ["x" * 21])]
)
def test_r4_profile_with_an_invalid_part_raises(args):
    with pytest.raises(ValueError):
        profile(*args)


def test_d2_check_returns_the_value_within_its_bounds_inclusive():
    assert check("abc", shortest=3, longest=3) == "abc"
    with pytest.raises(ValueError):
        check("ab", shortest=3, longest=5)
    with pytest.raises(ValueError):
        check("abcdef", shortest=3, longest=5)


def test_d2_check_strips_only_if_asked():
    assert check("  ab  ", shortest=1, longest=4, strip=True) == "ab"
    with pytest.raises(ValueError):
        check("  ab  ", shortest=1, longest=4)  # six characters
    assert check(" ab ", shortest=1, longest=4) == " ab "


def test_d2_check_without_word_wants_printable_and_allows_capitals_and_hyphens():
    assert check("A-b c", shortest=1, longest=9) == "A-b c"
    assert check("A-b c", shortest=1, longest=9, hyphens=True) == "A-b c"
    with pytest.raises(ValueError):
        check("a\tb", shortest=1, longest=9)


def test_d2_check_with_word_wants_lowercase_letters_and_digits():
    assert check("ab1", shortest=1, longest=9, word=True) == "ab1"
    for bad in ("Ab1", "a-b", "a b", "123"):
        with pytest.raises(ValueError):
            check(bad, shortest=1, longest=9, word=True)


def test_d2_check_with_word_and_hyphens_allows_hyphens():
    assert check("a-b-1", shortest=1, longest=9, word=True, hyphens=True) == "a-b-1"
    for bad in ("-", "A-b", "a b", "1-2"):
        with pytest.raises(ValueError):
            check(bad, shortest=1, longest=9, word=True, hyphens=True)


def test_r0_the_records_are_frozen():
    for record in (Profile("annlee", "Ann", ("a",)),):
        field = dataclasses.fields(record)[0].name
        with pytest.raises(dataclasses.FrozenInstanceError):
            setattr(record, field, None)
