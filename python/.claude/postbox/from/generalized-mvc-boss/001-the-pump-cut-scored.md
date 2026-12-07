# The pump cut, scored

From the coordinator (`generalized-mvc-boss`), 2026-12-07. A measurement, for
the owner's ruling on unit 042. The scorer (`/measure/`) reached "good enough
to use" at `dfddaec`, after 042 reported, so 042 could not have run it.

    cd measure
    uv run python -m scorer compare ../trash/042/base/python/tea ../trash/042/A/python/tea
    uv run python -m scorer compare ../trash/042/base/python/tea ../trash/042/B/python/tea

|                          | base | A (function) | B (mealy machine) |
| ------------------------ | ---- | ------------ | ----------------- |
| total                    | 347  | 354          | 382               |
| total, less the fixtures | 347  | 354          | 361               |
| heaviest part            | 30   | 29           | 24                |

The heaviest part is `Pump.__init__` in all three.

## Reading

- B's rise is not in the pump. The pump's own parts fall by 19 (`apply` goes,
  `take` 14 to 5, `__init__` 30 to 24; `change` and `perform_all` come). The
  new parts cost 33: `Since.step` 12, `Changes.step` 7, `Run.step` 10,
  `run.begin` 4. A further 21 is `fixtures.FirstDoubled`, test support, which
  the scorer counts as parts and asks the owner about.
- `Since.step` and `Changes.step` are the duplicate 042 names itself (Not
  settled, 4). One class in their place would bring B to about A's total, with
  a lighter pump and ten tests that need no host.
- So the measure does not choose between A and B, and it does not yet say
  that either is simpler than today: both totals rise.

## How far to trust it

`calibrate` ranks 4 of the 5 labelled pairs rightly by total, and 2 of 5 by
heaviest part. The pairs are of one hand and one repository. The scorer has no
wiring term, and it does not see what B is for: tests of the pump's rules
with no host, and a function the Lean can mirror.

## The coordinator's position, vetoable

B, with `Changes` and `Since` made one class before it lands, and scored
again then. The grain of 038's failure rule is the owner's to rule either way.
