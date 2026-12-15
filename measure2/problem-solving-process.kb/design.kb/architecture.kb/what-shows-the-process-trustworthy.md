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

> [!@bukzor] 2026-12-15, 25182370, answering what ends the trust-first
> phase
>
> You need to devise arguments from evidence that convince me.
> Something along the lines of: Show that you've done your best to
> prove it untrustworthy and failed.

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the sitting's
> consequence. The exit artifact is a written argument, one row per
> attempt to break the process: what was attacked, how, and what
> happened. The owner is its judge. Pass counts of the cases are
> evidence in it, not the test.

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the sitting's
> earlier draft exit test, two clean passes of the whole case suite in a
> row with every role case at 3/3 and no process change between them,
> followed by one whole-tree run on a small real sub-question, is
> superseded. A suite passing says only that the attempts it makes did
> not break the process; the owner asked what the attempts at breaking it
> were and how hard they tried.

Held meanwhile: the cases of each part, run as the plan in
[process-cases] has them, and the argument written as attempts to break
the process accumulate.

Undecided, each now evidence the argument carries, not a test of its own:

- what rate k of N a role case needs to count as passing;
- whether a whole-tree round is owed before the return to the real
  problem;
- what shows that making the process trustworthy is converging.

Closed by the owner accepting the argument.

[process-cases]: ../../../process-cases.md
