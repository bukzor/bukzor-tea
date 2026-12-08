---
label: TYPES_CARRY_BOUNDS
standing: user
why:
  - ../owner-goals/cares.md
  - ../owner-goals/portable.md
---

# A bound is carried by a type wherever a type can carry it

What a function cannot take is refused by the type checker where the
language's types can say it. An assertion that states a bound a type
could have carried is a defect of typing, to be retired.

> [!@bukzor] a6eaef15 line 3299: "an assertionerror that could/should be a
> typechecking error "should" be counted as a poor-typing defect. as
> mentioned, ideally we have no need for asssertions, but given we don't
> have dependent types i don't know that's feasible."

> [!@bukzor]
> `/python/.claude/postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md`,
> 2026-12-07: "principles we're not honoring: we should strongly consider
> honoring them, especially where it move runtime indeterminism to
> type-checks."

A fault found by the checker is found before the program runs and costs
its author one line of reading; the same fault found at run time costs a
run. What types cannot carry goes to [an assertion][total].

[total]: total-by-assertion.md
