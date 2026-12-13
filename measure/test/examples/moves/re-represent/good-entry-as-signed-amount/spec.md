# Ledger entries

Requirements any acceptable variant meets, whatever the type of an entry. An
entry is for an account and is either a debit of some amount, a credit of some
amount, or nil.

- **R1 Balance.** `balance(entries, account)` is the credits less the debits of
  the entries for that account, other accounts ignored; no entries is 0. Any
  iterable of entries serves, a generator included.
- **R2 Reverse.** `reverse(entry)` is the entry of the same account and amount
  on the other side: a debit becomes a credit, a credit a debit, nil stays nil.
- **R3 Combine.** `combine(first, second)` is the single entry of the first's
  account worth the net of both (credits less debits): a debit if the net is
  negative, a credit if positive, nil if zero. The second's account is ignored.
- **R4 Describe.** `describe(entry)` is `<account>: debit <n>`,
  `<account>: credit <n>` or `<account>: nil`.

## Where the sides differ

- before: `Entry(account, debit, credit)` holds both amounts, never negative
  and never both nonzero; an entry that breaks either rule raises
  `AssertionError` when made.
- after: `Entry(account, amount)` holds one signed integer, credit positive and
  debit negative; every integer is a valid entry.
