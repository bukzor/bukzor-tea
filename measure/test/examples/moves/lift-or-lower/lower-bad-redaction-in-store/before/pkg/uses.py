from .store import SECRET, LogStore


def export(store: LogStore) -> str:
    return "\n".join(SECRET.sub(r"\1=***", line) for line in store.read())


def audit(store: LogStore, user: str) -> list[str]:
    return [line for line in store.read() if user in line]


def leaked(store: LogStore) -> bool:
    return any(SECRET.search(line) for line in store.read())
