---
label: ECOSYSTEM_NAMES
standing: agent
why:
  - ../python-implementation.md
---

# P4 to P6 name TypeScript ecosystem libraries and say nothing for Python

The spec should say that Standard Schema and Effect are TypeScript's and
that Python's counterparts have not been looked at.

> [!DRAFT] agent-authored 2026-11-27, vetoable

P4 says "An adapter may accept a Standard Schema", and P5, P6 and
Addendum A.3 build the flavor adapter on Effect. Neither exists in
Python. The Python spike found nothing to name and tested nothing
Effect-like ([Python types][pt]), so the spec cannot honestly say the
requirement carries over.

Proposed addition to the end of P6:

> Standard Schema (P4) and Effect (P5, P6, Addendum A.3) are TypeScript
> libraries. Whether Python needs counterparts, and which, has not been
> examined.

[pt]: ../../../../spikes/python-types/README.md#spec-sentences-true-only-of-typescript-or-javascript
