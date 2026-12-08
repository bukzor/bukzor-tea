from .transport import Client


def get_user(client: Client, id: int) -> str:
    return client.get(f"/users/{id}")


def get_order(client: Client, id: int) -> str:
    return client.get(f"/orders/{id}")


def get_invoice(client: Client, id: int) -> str:
    return client.get(f"/invoices/{id}")
