from dataclasses import dataclass, field


@dataclass
class Mailer:
    outbox: list[tuple[str, str, str]] = field(default_factory=list[tuple[str, str, str]])

    def send(self, to: str, subject: str, body: str) -> None:
        self.outbox.append((to, subject, body))


@dataclass(frozen=True)
class Team:
    name: str
    address: str


BILLING = Team("billing", "billing@example.com")
SUPPORT = Team("support", "support@example.com")
SECURITY = Team("security", "security@example.com")


def notify(mailer: Mailer, team: Team, summary: str, detail: str) -> None:
    if len(summary) > 60:
        summary = summary[:57] + "..."
    body = f"{detail}\n\n-- \nSent by the shop to the {team.name} team."
    mailer.send(team.address, f"[{team.name}] {summary}", body)


def on_refund(mailer: Mailer, order: int, amount: int, reason: str) -> None:
    notify(mailer, BILLING, f"refund of {amount} on order {order}", reason)


def on_ticket(mailer: Mailer, ticket: int, subject: str, text: str) -> None:
    notify(mailer, SUPPORT, f"ticket {ticket}: {subject}", text)


def on_failed_login(mailer: Mailer, user: str, address: str) -> None:
    notify(mailer, SECURITY, f"failed login for {user}", f"from {address}")
