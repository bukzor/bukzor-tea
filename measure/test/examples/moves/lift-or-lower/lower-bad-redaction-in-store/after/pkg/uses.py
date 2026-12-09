from .store import SECRET, LogStore


def export(store: LogStore) -> str:
    return "\n".join(store.read())


def audit(store: LogStore, user: str) -> list[str]:
    return [line for line in store.read(raw=True) if user in line]


def leaked(store: LogStore) -> bool:
    return any(SECRET.search(line) for line in store.read(raw=True))
