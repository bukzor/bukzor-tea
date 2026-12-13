import pytest

from pkg.app import serve, setup, welcome


def test_r1_serve_reads_port_from_env():
    assert serve({"PORT": "9000"}) == "listening on 9000"


def test_r1_serve_defaults_to_8080():
    assert serve({}) == "listening on 8080"


def test_r2_bad_port_raises_value_error():
    with pytest.raises(ValueError):
        serve({"PORT": "http"})


def test_r3_welcome_greets_the_user():
    assert welcome("Ada") == "Hello, Ada!"
    assert welcome("") == "Hello, !"


def test_differs_setup_gives_port_and_greeting_together():
    assert setup({"PORT": "9000"}, "Ada") == (9000, "Hello, Ada!")
    assert setup({}, "") == (8080, "Hello, !")
    with pytest.raises(ValueError):
        setup({"PORT": "x"}, "Ada")
