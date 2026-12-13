# Notifying the shop's teams

Requirements any acceptable variant meets, whatever its internals. A mailer
records each mail it is asked to send as `(to, subject, body)`.

- **R1 Mailer.** A new `Mailer` has an empty `outbox`; `send(to, subject, body)`
  appends `(to, subject, body)` to it, in order.
- **R2 Refund.** `on_refund(mailer, order, amount, reason)` sends one mail to
  `billing@example.com`, subject `[billing] refund of <amount> on order
  <order>`, body `<reason>\n\n-- \nSent by the shop to the billing team.`
- **R3 Ticket.** `on_ticket(mailer, ticket, subject, text)` sends one mail to
  `support@example.com`, subject `[support] ticket <ticket>: <subject>`, body
  `<text>\n\n-- \nSent by the shop to the support team.`
- **R4 Failed login.** `on_failed_login(mailer, user, address)` sends one mail
  to `security@example.com`, subject `[security] failed login for <user>`, body
  `from <address>\n\n-- \nSent by the shop to the security team.`
- **R5 Long summaries.** Whatever is put after the team tag in the subject (the
  summary) is cut when it is longer than 60 characters: its first 57
  characters then `...`. A summary of exactly 60 is kept whole. The body is
  never cut.

## Where the sides differ

- before: one function per team, `notify_billing`, `notify_support`,
  `notify_security`, each `(mailer, summary, detail)`.
- after: one `notify(mailer, team, summary, detail)`, with `Team(name,
  address)` and the three teams as `BILLING`, `SUPPORT`, `SECURITY`; any other
  `Team` works the same way.
