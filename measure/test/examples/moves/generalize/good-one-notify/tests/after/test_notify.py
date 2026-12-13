import pytest

from pkg.notify import BILLING, SECURITY, SUPPORT, Mailer, Team, notify, on_failed_login, on_refund, on_ticket


def test_r1_mailer_records_mails_in_order():
    mailer = Mailer()
    assert mailer.outbox == []
    mailer.send("a@example.com", "one", "first")
    mailer.send("b@example.com", "two", "second")
    assert mailer.outbox == [("a@example.com", "one", "first"), ("b@example.com", "two", "second")]


def test_r2_refund_goes_to_billing():
    mailer = Mailer()
    on_refund(mailer, 17, 250, "damaged")
    assert mailer.outbox == [
        (
            "billing@example.com",
            "[billing] refund of 250 on order 17",
            "damaged\n\n-- \nSent by the shop to the billing team.",
        )
    ]


def test_r3_ticket_goes_to_support():
    mailer = Mailer()
    on_ticket(mailer, 4, "no login", "cannot sign in")
    assert mailer.outbox == [
        (
            "support@example.com",
            "[support] ticket 4: no login",
            "cannot sign in\n\n-- \nSent by the shop to the support team.",
        )
    ]


def test_r4_failed_login_goes_to_security():
    mailer = Mailer()
    on_failed_login(mailer, "ada", "10.0.0.1")
    assert mailer.outbox == [
        (
            "security@example.com",
            "[security] failed login for ada",
            "from 10.0.0.1\n\n-- \nSent by the shop to the security team.",
        )
    ]


def mail_with_summary_of(length: int, kind: str) -> tuple[str, str]:
    """The summary a handler was given, `length` long, and the one in the subject it sent."""
    mailer = Mailer()
    if kind == "refund":
        digits = "7" * (length - len("refund of 1 on order "))
        on_refund(mailer, int(digits), 1, "d")
        summary = f"refund of 1 on order {digits}"
    elif kind == "ticket":
        subject = "x" * (length - len("ticket 1: "))
        on_ticket(mailer, 1, subject, "d")
        summary = f"ticket 1: {subject}"
    else:
        user = "u" * (length - len("failed login for "))
        on_failed_login(mailer, user, "10.0.0.1")
        summary = f"failed login for {user}"
    assert len(summary) == length
    return summary, mailer.outbox[0][1].split("] ", 1)[1]


@pytest.mark.parametrize("kind", ["refund", "ticket", "login"])
def test_r5_summary_of_60_is_kept_whole(kind: str):
    summary, sent = mail_with_summary_of(60, kind)
    assert sent == summary


@pytest.mark.parametrize("kind", ["refund", "ticket", "login"])
def test_r5_summary_of_61_is_cut_to_57_and_an_ellipsis(kind: str):
    summary, sent = mail_with_summary_of(61, kind)
    assert sent == summary[:57] + "..."
    assert len(sent) == 60


def test_r5_body_is_never_cut():
    mailer = Mailer()
    on_refund(mailer, 1, 2, "r" * 500)
    assert mailer.outbox[0][2] == "r" * 500 + "\n\n-- \nSent by the shop to the billing team."


def test_differs_notify_takes_the_team():
    mailer = Mailer()
    notify(mailer, BILLING, "s", "d")
    notify(mailer, SUPPORT, "s", "d")
    notify(mailer, SECURITY, "s", "d")
    assert [(to, subject) for to, subject, _ in mailer.outbox] == [
        ("billing@example.com", "[billing] s"),
        ("support@example.com", "[support] s"),
        ("security@example.com", "[security] s"),
    ]
    assert mailer.outbox[2][2] == "d\n\n-- \nSent by the shop to the security team."


def test_differs_any_team_can_be_notified():
    mailer = Mailer()
    notify(mailer, Team("ops", "ops@example.com"), "disk full", "92%")
    assert mailer.outbox == [("ops@example.com", "[ops] disk full", "92%\n\n-- \nSent by the shop to the ops team.")]
