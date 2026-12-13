# Order statuses

Requirements any acceptable variant meets, whatever the type of a status. An
order is pending (1), shipped (2) or delivered (3).

- **R1 Label.** `label(status)` is `waiting` for pending, `on its way` for
  shipped and `arrived` for delivered.
- **R2 Cancelling.** `can_cancel(status)` is true for pending only.
- **R3 Unknown.** A number that is none of the three is not a status: asking
  for the label of it raises `ValueError`.

## Where the sides differ

- before: a status is a member of the enum `Status` (`PENDING`, `SHIPPED`,
  `DELIVERED`, valued 1, 2, 3). An unknown number fails when it is made into a
  status, `Status(4)`, with `ValueError`.
- after: a status is the bare integer 1, 2 or 3. `label` raises `ValueError`
  for any other integer; `can_cancel` checks nothing and is false for any
  integer but 1.
