from pkg.store import LogStore
from pkg.uses import audit, export, leaked


def store_of(*lines: str) -> LogStore:
    store = LogStore()
    for line in lines:
        store.append(line)
    return store


def test_r1_append_keeps_lines_unchanged_in_order():
    store = LogStore()
    assert store.lines == []
    store.append("b password=x")
    store.append("a")
    assert store.lines == ["b password=x", "a"]


def test_r2_export_redacts_secret_values_and_joins_lines():
    store = store_of("login ada password=hunter2", "ok", "api token=abc123 used")
    assert export(store) == "login ada password=***\nok\napi token=*** used"


def test_r2_export_of_nothing_is_empty():
    assert export(LogStore()) == ""


def test_r2_export_redacts_every_secret_on_a_line():
    assert export(store_of("password=a token=b")) == "password=*** token=***"


def test_r2_export_keeps_what_is_not_a_secret():
    assert export(store_of("PASSWORD=x password= token")) == "PASSWORD=x password= token"


def test_r3_audit_gives_matching_lines_as_stored():
    store = store_of("ada login password=pw", "bob login", "ada logout")
    assert audit(store, "ada") == ["ada login password=pw", "ada logout"]
    assert audit(store, "nobody") == []


def test_r4_leaked_looks_at_the_stored_lines():
    assert leaked(store_of("ok", "token=abc"))
    assert not leaked(store_of("ok", "TOKEN=abc", "password="))
    assert not leaked(LogStore())


def test_differs_read_redacts_unless_raw():
    store = store_of("password=x", "y")
    assert store.read() == ["password=***", "y"]
    assert store.read(raw=True) == ["password=x", "y"]


def test_differs_read_gives_a_copy_either_way():
    store = store_of("password=x", "y")
    store.read().append("z")
    store.read(raw=True).append("z")
    assert store.lines == ["password=x", "y"]
