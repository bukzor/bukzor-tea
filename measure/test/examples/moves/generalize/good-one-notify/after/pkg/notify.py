from dataclasses import dataclass, field

BILLING = "billing@example.com"
SUPPORT = "support@example.com"
SECURITY = "security@example.com"


@dataclass
class Mailer:
    outbox: list[tuple[str, str]] = field(default_factory=list[tuple[str, str]])

    def send(self, to: str, body: str) -> None:
        self.outbox.append((to, body))


def notify(mailer: Mailer, team: str, body: str) -> None:
    mailer.send(team, body)


def on_refund(mailer: Mailer, order: int, amount: int) -> None:
    notify(mailer, BILLING, f"refund of {amount} on order {order}")


def on_ticket(mailer: Mailer, ticket: int, subject: str) -> None:
    notify(mailer, SUPPORT, f"ticket {ticket}: {subject}")


def on_failed_login(mailer: Mailer, user: str) -> None:
    notify(mailer, SECURITY, f"failed login for {user}")
