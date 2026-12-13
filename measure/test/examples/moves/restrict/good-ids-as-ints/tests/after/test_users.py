import pytest

from pkg.users import Directory, User

ADA = User("Ada", "ada@example.com")
BO = User("Bo", "bo@example.com")


def directory() -> Directory:
    return Directory({1: ADA, 7: BO})


def test_r1_load_gives_the_user_for_the_id():
    assert directory().load(1) == ADA
    assert directory().load(7) == BO


def test_r1_load_of_an_unknown_id_raises_key_error():
    with pytest.raises(KeyError):
        directory().load(2)


def test_r2_link_is_the_id_in_a_path_without_a_lookup():
    assert directory().link(7) == "/u/7"
    assert directory().link(2) == "/u/2"


def test_r3_display_name_is_the_users_name():
    assert directory().display_name(1) == "Ada"
    with pytest.raises(KeyError):
        directory().display_name(2)


def test_r4_mention_is_a_link_with_the_name():
    assert directory().mention(7) == "[Bo](/u/7)"
    with pytest.raises(KeyError):
        directory().mention(2)


def test_differs_a_digit_string_is_not_converted():
    with pytest.raises(KeyError):
        directory().load("7")  # type: ignore[arg-type]
    with pytest.raises(KeyError):
        directory().display_name("7")  # type: ignore[arg-type]
    assert directory().link("7") == "/u/7"  # type: ignore[arg-type]


def test_differs_none_is_not_special():
    assert directory().link(None) == "/u/None"  # type: ignore[arg-type]
    with pytest.raises(KeyError):
        directory().load(None)  # type: ignore[arg-type]
    with pytest.raises(KeyError):
        directory().display_name(None)  # type: ignore[arg-type]
    with pytest.raises(KeyError):
        directory().mention(None)  # type: ignore[arg-type]
