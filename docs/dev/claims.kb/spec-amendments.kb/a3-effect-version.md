---
label: A3_EFFECT_VERSION
standing: agent
why:
  - ../findings.kb/effect-a3-compiles.md
---

# A.3 says the names are from Effect v3, and the current Effect release is v4

A.3 should name the Effect major version it was checked against and state
the one rename that v4 needs, `Effect.async` becoming `Effect.callback`.

> [!DRAFT] agent-authored 2026-11-27, vetoable

A.3 now reads, in part:

> The names below are from Effect v3 and must be checked against the
> version in use.

That is true, and the check has now been done ([finding][f]). The sketch
compiles verbatim on Effect 3.22.5. On Effect 4.1.6, the current release,
one identifier changes, `Effect.async` to `Effect.callback`, and
`fromEffect`, `fromStream` and the runtime calls compile unchanged. Other
renames between the majors exist, and one source file cannot compile on
both.

Proposed text for that sentence:

> The names below are from Effect 3.22. On Effect 4, `Effect.async` is
> spelled `Effect.callback`; the rest of the sketch compiles unchanged.

The version range the flavor package accepts is a separate edit
([flavor package rules][p5]).

[f]: ../findings.kb/effect-a3-compiles.md
[p5]: p5-flavor-package-rules.md
