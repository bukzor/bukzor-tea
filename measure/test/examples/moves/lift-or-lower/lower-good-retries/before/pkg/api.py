from .transport import Client

ATTEMPTS = 3


def get_user(client: Client, id: int) -> str:
    for _ in range(ATTEMPTS):
        try:
            return client.get(f"/users/{id}")
        except TimeoutError:
            pass
    raise TimeoutError(f"/users/{id}")


def get_order(client: Client, id: int) -> str:
    for _ in range(ATTEMPTS):
        try:
            return client.get(f"/orders/{id}")
        except TimeoutError:
            pass
    raise TimeoutError(f"/orders/{id}")


def get_invoice(client: Client, id: int) -> str:
    for _ in range(ATTEMPTS):
        try:
            return client.get(f"/invoices/{id}")
        except TimeoutError:
            pass
    raise TimeoutError(f"/invoices/{id}")
