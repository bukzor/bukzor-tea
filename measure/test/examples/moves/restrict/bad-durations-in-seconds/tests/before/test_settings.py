import pytest

from pkg.settings import retry_delay, seconds, session_lifetime, timeout

ALL = [timeout, retry_delay, session_lifetime]
KEYS = ["timeout", "retry_delay", "session_lifetime"]


def test_r1_each_setting_reads_its_own_key():
    config = {"timeout": "1s", "retry_delay": "2s", "session_lifetime": "3s"}
    assert [read(config) for read in ALL] == [1, 2, 3]


@pytest.mark.parametrize("read", ALL)
def test_r1_a_missing_key_raises_key_error(read):
    with pytest.raises(KeyError):
        read({})


@pytest.mark.parametrize(("read", "key"), list(zip(ALL, KEYS)))
def test_r2_seconds_are_read_as_written(read, key: str):
    assert read({key: "30s"}) == 30
    assert read({key: "0s"}) == 0
    assert read({key: "-5s"}) == -5


@pytest.mark.parametrize(("read", "key"), list(zip(ALL, KEYS))[1:])
def test_r3_minutes_and_hours_are_converted(read, key: str):
    assert read({key: "5m"}) == 300
    assert read({key: "2h"}) == 7200
    assert read({key: "0m"}) == 0


@pytest.mark.parametrize(("read", "key"), list(zip(ALL, KEYS)))
@pytest.mark.parametrize("text", ["xs", "1.5s", "s"])
def test_r4_a_number_that_is_not_whole_raises_value_error(read, key: str, text: str):
    with pytest.raises(ValueError):
        read({key: text})


def test_differs_seconds_reads_every_unit():
    assert seconds("30s") == 30
    assert seconds("5m") == 300
    assert seconds("2h") == 7200


def test_differs_timeout_reads_minutes_and_hours_too():
    assert timeout({"timeout": "5m"}) == 300
    assert timeout({"timeout": "2h"}) == 7200


@pytest.mark.parametrize("text", ["30", "5d"])
def test_differs_no_unit_or_another_unit_raises_key_error(text: str):
    with pytest.raises(KeyError):
        seconds(text)
    for read, key in zip(ALL, KEYS):
        with pytest.raises(KeyError):
            read({key: text})


def test_differs_an_empty_text_raises_index_error():
    with pytest.raises(IndexError):
        seconds("")
