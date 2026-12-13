--- # workaround: anthropics/claude-code#13003
git-caution: personal
triggers:
    - when: you are a session the owner or the coordinator named, or are about to change a path your task did not give you
      read: .claude/must-read.kb/when/acting-as-a-named-session.md
    - when: nothing you may do can go on until the owner acts
      read: .claude/must-read.kb/when/blocked-on-the-owner.md
    - when: you have amended a claim ledger that has an `X.certification.d/` beside it
      read: .claude/must-read.kb/after/amending-a-certified-ledger.md
    - when: you need why the design is as it is, the plans in flight, or what waits for the owner
      read: .claude/must-read.kb/when/orienting-to-the-design-or-the-work-in-flight.md
---

# bukzor-tea

A generalization of MVC that applies to any subsystem, with a TEA-style library
as its first use.

Several sessions work this tree at once. Change only what your task names, and
name the paths in every `git add` and commit. ([!DRAFT] agent-authored
2026-12-13, vetoable.)

> [!@bukzor] 2026-12-13: "each parent-directory CLAUDE.md should, MUST apply to
> **all** agents launched in subdirectories / to the extent it doesn't, content
> should be removed or moved to subdirectories or must-read occasions"

So this file holds only what binds every agent launched anywhere beneath it.
What binds some of them is in `.claude/must-read.kb/`, one file per occasion,
each with a trigger above.
