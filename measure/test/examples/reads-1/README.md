# Packet reads-1: six pairs for READ_FOR_ONE's frozen count

> [!DRAFT] agent-authored 2026-12-12 by the builder of this packet
> ([brief](BRIEF.md)), vetoable: the choice of pairs.

Built after `reads.rule.md` froze (7a56298). Each pair's two designs were
put at `a/` and `b/` by a draw from Python's `secrets` (`work/designs.py`),
recorded nowhere but in the code; each side's `rows.json` and
`diagnostics.json` are the scorer's, by `pnpm run record:examples`. Each
`premise.md` is the world the pair is judged in.

| pair | what differs | its twin | premise |
| --- | --- | --- | --- |
| `bundle-or-split--3-users-need-both--library` | two jobs sharing nothing, returned together by one function or each by its own; three formatters each needing both | `../../test/examples/held-out/bundle-or-split--3-users-need-both` | library |
| `named-or-bare--1-site--library` | a rate written once as a number, or named by a module constant | `../../test/examples/held-out/named-or-bare--1-site` | library |
| `all-lists-three-or-one--library` | two rules and a function adding their results; `__all__` lists all three, or the adding function alone (generalize or restrict) | none | library |
| `with-or-without-composer--library` | two rules, with or without a function formatting both results into one string (drop or defer) | none | library |
| `two-functions-or-one-with-flag--library` | one formula with two sets of constants, as two functions or as one function choosing by a flag (generalize or restrict) | none | library |
| `four-steps-whole-or-split--whole-codebase` | four steps of two cases, each working on the one before's result, in one function or each in its own with a composer (a cut inside one concern) | none | whole codebase |

Each twin counts as its pair by the scorer's rows, `structure.rule.md` and
`untold.rule.md`; only the premise differs, and with it the counts that
read the premise. The last four are where READ_FOR_ONE's count and the
scorer's totals rank the sides differently, or one ties where the other
does not, by the builder's hand count (`work/counts.md`).
