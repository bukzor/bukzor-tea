# An account's balance, floored and not

Requirements any acceptable variant meets, whatever its internals. All amounts
are integers; the net is `credits - debits`.

- **R1 Spendable.** `spendable(credits, debits)` is the net, but never below 0.
- **R2 Statement.** `statement(credits, debits)` is `balance: <n>`, where `n` is
  the net, never below 0.
- **R3 Audit.** `audit(credits, debits)` is `net: <n>`, where `n` is the net
  itself, negative when debits exceed credits.

## Where the sides differ

- before: `balance(credits, debits)` is the net, unfloored; the floor is
  applied separately in `spendable` and `statement`.
- after: `balance(credits, debits, floor)` takes a required third argument:
  with `floor` true it never goes below 0, with `floor` false it is the net.
  Calling it without `floor` raises `TypeError`.
