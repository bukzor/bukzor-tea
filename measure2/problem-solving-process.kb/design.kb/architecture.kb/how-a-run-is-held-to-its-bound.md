---
label: RUN_LIMITS
standing: open
holder: agent
why:
  - ../requirements.kb/bounded-work.md
  - ../requirements.kb/spend-is-limited-and-earned.md
  - how-large-a-budget.md
  - spend-counts-every-party.md
---

# How is a run held to its time and its spend, and how is every run billed?

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. Held meanwhile: nothing holds a run. `drive` waits for it
> however long it takes and passes no cost cap. A run that never
> returns a result event gets no record, and a resume that never returns
> one adds nothing to its bill. The register's row "budgets are
> recorded, not enforced" is read by a sitting, after the fact. The
> answer held is
> `how-a-run-is-held-to-its-bound/killed-at-twice-capped-at-what-remains.md`,
> and the answers it beat are beside it.

How large the budget is stays `how-large-a-budget.md`. This asks only
how it is kept. Closed by the round-1 attacks on T3's bound and T4's
count passing once the held answer is built.

> [!@bukzor] 2026-12-16, 25182370
>
> I'd like to not lean that hard on "instruction", if we can help it

> [!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan,
> vetoable: every **worker**, a unit as much as a role run, is held by
> one table, `measure2/packages/launch/src/launch/bounds.yaml`: told its
> minutes and dollars, reminded as its minutes pass by a hook the box
> runs after each tool call (the harness already reminds it of dollars),
> killed at twice its minutes, capped at its dollars, and billed from
> its result or, killed, from its transcripts. Before any launch the
> table's machine rows are read, and a launch is refused below them.
