---
label: PYTHON_IMPLEMENTATION
standing: user
authority:
  address: >-
    docs/dev/design-space-exploration.md, User inputs, as committed in
    "Plan a second wave of explorations; record first-wave receipts"
  words: >-
    the library will probably also be implemented in Python, in parallel,
    because that is where the user reads code most fluently
  about: the languages the library is implemented in
---

# The library will probably have a Python implementation beside the TypeScript one

> [!@bukzor] 2026-11-27, recorded sensatim in the plan: the library will
> probably also be implemented in Python, in parallel, because that is
> where the user reads code most fluently.

The ruling says "probably": Python is a likely target, not a committed
one.

> [!DRAFT] agent-authored 2026-11-27, vetoable: what this ledger takes
> from the ruling.
>
> - A decision is weighed in both languages wherever the spikes measured
>   both. A candidate that is good in TypeScript and poor in Python
>   carries that cost in its own file.
> - A sentence of `SPEC.md` that is true only of JavaScript is a defect
>   to be reworded, filed under `spec-amendments.kb/`.
> - The stated reason for Python is that the user reads it. So the
>   readability of Python code and of its type errors counts as much as
>   it does in TypeScript.
