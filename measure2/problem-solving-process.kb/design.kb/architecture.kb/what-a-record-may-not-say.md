---
label: SELF_DEFEATING_RECORDS
standing: open
holder: agent
why:
  - ../requirements.kb/named-givens.md
  - ../requirements.kb/rerunnable-check.md
  - ../requirements.kb/independent-acceptance.md
---

# Which records are well-formed and still defeat what they are for?

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. Two such records were found by the round-1 attacks:
>
> - a verdict `accepted` whose own `check-exit` is not 0
>   (`attack_b_accepted_failed_check`), which derives `holds`, though
>   nothing derived reads `check-exit`;
> - a given whose `commit` names a ref such as `HEAD` or a branch
>   (`attack_b_moving_given`), which lint resolves and so passes, though
>   the given then moves with every commit.
>
> The answers held are `what-a-record-may-not-say/refused-by-the-schema.md`
> and, since the design sitting's ruling of 2026-12-15,
> `what-a-record-may-not-say/drive-reruns-the-check.md`. The answers they
> beat are beside them.

Closed by those two attacks passing once the held answer is built. A
third such record found by a later round reopens the question of
whether a schema is the right place.

> [!DRAFT] agent-authored 2026-12-15, unit 024
> (`measure2/process-trust.kb/2026-12-15-024-round-2-breaks-fixed.md`),
> vetoable. Round 2 found two more (`../../../process-trust.kb/seeds-3.md`,
> breaks 1 and 7), and they split the question:
>
> - a `{ruling, by: owner}` given in a record a run adds: well-formed, and
>   it says the owner ruled. Whether it is true depends on who wrote the
>   record, which no schema sees. It is refused by lint's `givens` rule
>   instead: a ruling given stands only in a root question, which no
>   action adds (`what-each-action-may-add.md`); a run cites that question
>   by path and commit.
> - a number `.inf` or `.nan` (a question's `budget-minutes`): every bound
>   admits `.nan`, and `.inf` passes `exclusiveMinimum`. It is refused by
>   the schema after all, every schema at once: `ratchet`'s validators
>   take a JSON `number` to be finite, as JSON's are.
>
> So a schema is the place for what a record says by itself, and lint for
> what depends on where the record stands.
