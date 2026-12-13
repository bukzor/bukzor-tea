# What the measure is for

[!DRAFT] 2026-12-12 unless marked otherwise. Vetoable. Written with the owner
by the session `clean-room-design`, blind to the work here
(`~/claude/blind/clean-room-design-2026-12-12/`, 5aac28c); kept here by the
coordinator. Its design, procedure and comparison are under `clean-room/`,
frozen as of that commit.

## What it's for

A measure that guides refactoring and redesign: among variants that all meet
the acceptance criteria, lower is better.

> [!@bukzor] 2026-12-12: the goal's name moves from "simple" to **lower cost
> of change**. Reading counts: a longer codebase that is easier to read,
> understand and reason about is "simpler, unquestionably."

> [!@bukzor] 2026-12-12, on `clean-room/compare.md`'s rulings (written into
> bukzor-tea's `docs/dev/unruled.kb/040`, 68eca59): "lower cost of change"
> replaces "simpler" as the measure's goal there too. Callers are always
> presumed unknown, so the whole-codebase premise goes. Tests are read "as
> both assertion and harness". And: "the 'thin waist' was an offhand
> comment and I fear it's been vastly overfit. system should do what's
> best, rather. I do like the entropy measures, but they should be
> eliminated if they don't serve goals."

## Requirements

- **Wide domain.** It is used by unsupervised agents among others, so it must
  be computable with no human judge. [!@bukzor] 2026-12-12
- **Cheap and mechanical.** Static analysis, not running an agent per change.
  Measured cost of change (an agent actually making changes) is the ground
  truth; cheap proxies are checked against it. [!@bukzor] 2026-12-12
  - Withdrawn in practice, pending the owner's rethink. [!@bukzor]
    2026-12-12 ~23:40, of the harness that takes an agent's tokens as the
    cost of change, after seeing that the pilot's diffs were the same size
    on both sides of every pair: "it's clear to me that this process is
    bunk, ill-conceived. we'll figure out something better tomorrow."
    Their own proposal just before: "i'd ask for the same change on several
    implementations then simply measure how much change occurred: tokens,
    lines, names" (`/.claude/todo.kb/2026-12-11-000-An-explainer-for-the-owner.md`).
- **Callers are presumed impossible to list.** Callers are often unknown
  people or future code, so the measure must not depend on enumerating them.
  [!@bukzor] 2026-12-12
- **No "likely changes" in the ontology,** if that can be done. If it can't,
  that is a major finding in itself. [!@bukzor] 2026-12-12
  - Held by an equal weight over every single-decision change, enumerated
    and fixed in advance. Trade-offs need some weight on how wide changes
    run, and this one carries no likelihood. [!@bukzor] 2026-12-12, asked
    whether that weight keeps "likely changes" out: "yes, equal weight
    counts, pretty sure". And to `auditor`, giving the requirement's
    purpose: "The main reason for my assertion of \"no likely changes in
    the ontology\" was that, on the face of it, estimating and weighting
    such would be terribly complex. If we can get the same effect for
    cheap, the reason for the ruling goes away." What counts as one
    decision is fixed before any pair is scored. ([!DRAFT] the auditor's
    condition, vetoable.)

## Rulings on specifics

- A function *can* justify itself by hiding its body, and that is independent
  of how many callers it has. [!@bukzor] 2026-12-12
- Pleasant to read cold and teaching the domain are presumed to be covered by
  cost of change, given a careful definition. [!@bukzor] 2026-12-12

## Results must make precise

> [!@bukzor] 2026-12-12, sensatim:
>
> - when the number of callers has no bearing on the measure, and its
>   inverse: the cases that need a weighted trade-off;
> - how cost of change relates to reading cold;
> - that whenever one variant beats another for every single-decision change,
>   the stand-in must rank it lower.

## Deliverable of this session

> [!@bukzor] 2026-12-12: not an implementation and not data. A believable
> procedure from the design to a solid product, naming the underdefined
> parts and how to define or mitigate each. Someone else may carry it out.

Variants are compared under requirements (the set of acceptable behaviors),
not under the acceptance criteria as written. See `clean-room/design.md`.
