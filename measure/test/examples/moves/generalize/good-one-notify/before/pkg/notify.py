from dataclasses import dataclass, field


@dataclass
class Mailer:
    outbox: list[tuple[str, str]] = field(default_factory=list[tuple[str, str]])

    def send(self, to: str, body: str) -> None:
        self.outbox.append((to, body))


def notify_billing(mailer: Mailer, body: str) -> None:
    mailer.send("billing@example.com", body)


def notify_support(mailer: Mailer, body: str) -> None:
    mailer.send("support@example.com", body)


def notify_security(mailer: Mailer, body: str) -> None:
    mailer.send("security@example.com", body)


def on_refund(mailer: Mailer, order: int, amount: int) -> None:
    notify_billing(mailer, f"refund of {amount} on order {order}")


def on_ticket(mailer: Mailer, ticket: int, subject: str) -> None:
    notify_support(mailer, f"ticket {ticket}: {subject}")


def on_failed_login(mailer: Mailer, user: str) -> None:
    notify_security(mailer, f"failed login for {user}")
