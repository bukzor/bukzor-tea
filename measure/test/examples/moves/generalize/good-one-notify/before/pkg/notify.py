from dataclasses import dataclass, field


@dataclass
class Mailer:
    outbox: list[tuple[str, str, str]] = field(default_factory=list[tuple[str, str, str]])

    def send(self, to: str, subject: str, body: str) -> None:
        self.outbox.append((to, subject, body))


def notify_billing(mailer: Mailer, summary: str, detail: str) -> None:
    if len(summary) > 60:
        summary = summary[:57] + "..."
    body = f"{detail}\n\n-- \nSent by the shop to the billing team."
    mailer.send("billing@example.com", f"[billing] {summary}", body)


def notify_support(mailer: Mailer, summary: str, detail: str) -> None:
    if len(summary) > 60:
        summary = summary[:57] + "..."
    body = f"{detail}\n\n-- \nSent by the shop to the support team."
    mailer.send("support@example.com", f"[support] {summary}", body)


def notify_security(mailer: Mailer, summary: str, detail: str) -> None:
    if len(summary) > 60:
        summary = summary[:57] + "..."
    body = f"{detail}\n\n-- \nSent by the shop to the security team."
    mailer.send("security@example.com", f"[security] {summary}", body)


def on_refund(mailer: Mailer, order: int, amount: int, reason: str) -> None:
    notify_billing(mailer, f"refund of {amount} on order {order}", reason)


def on_ticket(mailer: Mailer, ticket: int, subject: str, text: str) -> None:
    notify_support(mailer, f"ticket {ticket}: {subject}", text)


def on_failed_login(mailer: Mailer, user: str, address: str) -> None:
    notify_security(mailer, f"failed login for {user}", f"from {address}")
