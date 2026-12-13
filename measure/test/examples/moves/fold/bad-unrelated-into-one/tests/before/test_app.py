import pytest

from pkg.app import greeting, read_port, serve, welcome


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


def test_differs_read_port_and_greeting_are_functions_of_their_own():
    assert read_port({"PORT": "9000"}) == 9000
    assert read_port({}) == 8080
    with pytest.raises(ValueError):
        read_port({"PORT": "x"})
    assert greeting("Ada") == "Hello, Ada!"
