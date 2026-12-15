---
label: SCHEMA_REFUSES
standing: agent
todo: true
why:
  - ../../requirements.kb/named-givens.md
  - ../../requirements.kb/rerunnable-check.md
  - ../../requirements.kb/accepted-is-frozen.md
---

# The schemas refuse an accepted verdict whose check failed, and a given that names a ref

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The held answer to `../what-a-record-may-not-say.md`.

- `verdict.jsonschema.yaml`: a verdict `accepted` has `check-exit: 0`. A
  check exits 0 if and only if its finding follows, whether the finding
  supports the claim or refutes it, so an accepted finding whose check
  failed contradicts itself.
- `given.jsonschema.yaml`: a file given's `commit` is a hex object id,
  `^[0-9a-f]{7,40}$`. A ref is a name for whatever it points at later,
  and a given is fixed. Every given on `questions/` and in the cases is
  already an 8-digit id.

> [!DRAFT] the design sitting, 2026-12-15, vetoable: the `check-exit`
> rule is now a second line, kept for trees written by hand. For runs, the
> driver's own rerun of the check comes first (`drive-reruns-the-check.md`).

A record the schema refuses fails lint, so the run that wrote it is
resumed once with the problem, and otherwise has nothing carried
(`../what-writes-the-tree/carry-from-a-copy.md`). The contradiction
never enters the tree.

## The cause

Each schema checked a record's shape and not the one relation that the
record exists to state: that the check passed, or that the given is
fixed.

## The attacks it closes

- T1: `attack_b_accepted_failed_check`.
- T2: `attack_b_moving_given`.

## What it deletes or makes unneeded

Nothing is deleted. The acceptor's prose rule "accept only what you
failed to break" is no longer the only guard on a failing check.

## What it costs

- Owner's time: about 1 minute.
- Fable: none.
- Generic quota: about $1, two schema rules and their tests. The plan
  re-runs the accept role's cases at N=5, about $1.5, since its
  instructions point at the schema.
