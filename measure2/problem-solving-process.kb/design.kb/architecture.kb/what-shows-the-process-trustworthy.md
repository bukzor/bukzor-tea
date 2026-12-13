---
label: TRUST_SHOWN
standing: open
holder: agent
why:
  - ../goals.kb/trust-the-process-before-the-real-problem.md
  - ../goals.kb/scale-follows-trust.md
  - ../requirements.kb/spend-is-limited-and-earned.md
  - trust-by-whole-problem-rounds.md
---

# What shows the process is trustworthy, and that making it so is converging?

> [!@bukzor] 2026-12-13, 25182370: "you're thinking too concretely
> about the acceptance criteria and the testing methodology / devise
> synthetic test cases of subsystems that prove the subsystem meets
> acceptance criteria. / writing C code surely isn't an essentially
> complexity, in that framing. / more, optimize agressively for
> iteration speed. / designing things such that an iteration
> *necessarily* needs to wait up to ten minutes is crazy to me."

> [!@bukzor] 2026-12-13, 25182370: "failure to converge on that
> meta-task is a failure itself."

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, the plan in [process-cases]. Each part of the process is
> shown to meet its criteria by cases of that part alone, each isolating
> its condition by construction:
>
> - the machinery (`ratchet` lint, derive, next, drive): a tree, a
>   scripted stand-in for the model, and the state, stop and commits
>   expected; no model, milliseconds;
> - one role: a small fixture tree and one headless run of the role on
>   it, passing at a rate, k of N runs side by side;
> - the driving party: scripted `drive` outputs and one cheap headless
>   manager.
>
> The whole suite is one command that finishes in about a minute. A
> whole-tree round is the rarest and last test, run once after the cases
> pass, on the neutral copy of a set. The answer it replaced is
> `trust-by-whole-problem-rounds.md`.

Undecided:

- what rate k of N is enough for a role case to pass;
- when a whole-tree round is still owed;
- what shows that making the process trustworthy is converging.

Closed by the owner's ruling on these, or by a suite that settles them.

[process-cases]: ../../../process-cases.md
