---
label: LAZY_READS
standing: open
why:
  - a-dense-source-is-sampled.md
  - ../principles/what-churns-is-deferred.md
---

# Should a dense source be read only when a program needs the reading?

Today the host reads every dense source before every event, whether or
not a subscription will use the reading.

> [!@bukzor] a6eaef15 line 2840: "I wonder how much work it would take to get
> these to be lazily evaluated, called upon need. But if it's going to cause
> complication and churn, save it for later."

A program whose host reads cost it something would settle that this is
worth building; unit 034's report
(`/python/.claude/rationalize.kb/2026-12-06-034-the-host-does-the-sampling.md`)
says what each grade of it would take.
