# Requirements: moving money between accounts (`pkg.accounts`)

`Account(owner, balance)` is a mutable record of ints; `InsufficientFunds` is
an exception.

- R1 `pay_bill(account, biller, amount)`, `withdraw(account, cash, amount)`
  and `send_gift(giver, receiver, amount)` each move `amount` from the first
  account's balance to the second's, and return `None`.
- R2 Each is allowed down to a zero balance: an amount equal to the first
  account's balance succeeds.
- R3 When `amount` is over the first account's balance, each raises
  `InsufficientFunds(owner, amount)` (the first account's owner, and the
  amount), and no balance changes.
- R4 An amount of 0 changes nothing. A negative amount is not rejected: it
  moves money the other way.

## Where the sides differ

- D1 before: `transfer(source, target, amount)` makes the check of R3 itself,
  so is the function that raises; and the three above call it.
- D2 after: `transfer(source, target, amount)` does not check: it moves
  `amount` whatever the balance, leaving the source negative. Each of the
  three makes the check of R3 before calling it.
