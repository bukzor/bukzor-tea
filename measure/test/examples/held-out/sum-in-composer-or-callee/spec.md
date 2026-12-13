# Spec: charge

Module `pkg.calls`: `charge(minutes: int, zone: int) -> int` is the sum of two
parts.

- R1 Usage: `minutes > 100` costs a flat 300; otherwise `minutes * 3`.
  (So 100 minutes is 300, 101 is 300, 99 is 297.)
- R2 Connection: `zone > 1` adds 50; otherwise 10.
- R3 `charge` is usage plus connection, e.g. `charge(10, 1) == 40`,
  `charge(10, 2) == 80`, `charge(101, 1) == 310`, `charge(101, 2) == 350`.
- R4 `usage(minutes)` is also public, with R1's behaviour.

## Where the sides differ

How the connection part is exposed. Side a: `with_connection(amount, zone)`
returns `amount + 50` (zone > 1) or `amount + 10`. Side b:
`connection(zone)` returns 50 or 10.
