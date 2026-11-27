---
label: PACKAGING_NEUTRAL
standing: agent
why:
  - ../python-implementation.md
---

# P1 and P2 speak npm, and the acceptance test asks for a bundle

The packaging requirements should give each language's naming and say
which npm notions have no Python counterpart.

> [!DRAFT] agent-authored 2026-11-27, vetoable

The spec now says:

> **P1.** ... separate adapter packages, named `@bukzor/tea-<name>`
> ...
> **P2.** ... View adapters declare theirs as a peer dependency.

and the acceptance test ends: "A bundle of the plain-handler build
contains no Effect code." The Python spike lists these as npm notions:
a Python port would ship `bukzor-tea-<name>` distributions
([Python types][pt]). It names extras and no bundle criterion as the
counterparts; extras are not a peer dependency, and the spike tested
none of this.

Proposed text: P1 gains "(`bukzor-tea-<name>` on PyPI)". P2's last
sentence gains "where the ecosystem has the notion; Python has none for
a peer dependency". The acceptance bullet becomes: "In TypeScript, a
bundle of the plain-handler build contains no Effect code; in Python, an
application that skips the flavor adapter never imports Effect".

[pt]: ../../../../spikes/python-types/README.md#spec-sentences-true-only-of-typescript-or-javascript
