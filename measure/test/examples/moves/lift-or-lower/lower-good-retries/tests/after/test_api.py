import pytest

from pkg.api import get_invoice, get_order, get_user
from pkg.transport import Client


def flaky(failures: int, body: str = "ok", error: type[Exception] = TimeoutError):
    """A `send` that fails `failures` times, then gives `body`; and the paths it was sent."""
    paths: list[str] = []

    def send(path: str) -> str:
        paths.append(path)
        if len(paths) <= failures:
            raise error("slow")
        return body

    return send, paths


def test_r1_each_getter_asks_for_its_path():
    send, paths = flaky(0, "body")
    client = Client(send)
    assert get_user(client, 7) == "body"
    assert get_order(client, 8) == "body"
    assert get_invoice(client, 9) == "body"
    assert paths == ["/users/7", "/orders/8", "/invoices/9"]


@pytest.mark.parametrize("failures", [1, 2])
def test_r2_timeouts_are_retried(failures: int):
    send, paths = flaky(failures, "late")
    assert get_user(Client(send), 7) == "late"
    assert paths == ["/users/7"] * (failures + 1)


@pytest.mark.parametrize(("getter", "path"), [(get_user, "/users/7"), (get_order, "/orders/7"), (get_invoice, "/invoices/7")])
def test_r3_three_timeouts_give_up_with_the_path(getter, path: str):
    send, paths = flaky(99)
    with pytest.raises(TimeoutError) as caught:
        getter(Client(send), 7)
    assert caught.value.args == (path,)
    assert paths == [path] * 3


def test_r4_other_errors_are_not_retried():
    send, paths = flaky(99, error=ConnectionError)
    with pytest.raises(ConnectionError):
        get_order(Client(send), 7)
    assert paths == ["/orders/7"]


def test_r5_success_is_sent_once():
    send, paths = flaky(0)
    get_invoice(Client(send), 7)
    assert paths == ["/invoices/7"]


def test_differs_client_get_retries_and_gives_up_itself():
    send, paths = flaky(2, "late")
    assert Client(send).get("/x") == "late"
    assert paths == ["/x"] * 3
    send, paths = flaky(99)
    with pytest.raises(TimeoutError) as caught:
        Client(send).get("/x")
    assert caught.value.args == ("/x",)
    assert paths == ["/x"] * 3


def test_differs_the_attempts_are_the_clients():
    send, paths = flaky(99)
    with pytest.raises(TimeoutError):
        get_user(Client(send, attempts=5), 7)
    assert paths == ["/users/7"] * 5
    send, paths = flaky(1)
    with pytest.raises(TimeoutError):
        get_user(Client(send, attempts=1), 7)
    assert paths == ["/users/7"]
