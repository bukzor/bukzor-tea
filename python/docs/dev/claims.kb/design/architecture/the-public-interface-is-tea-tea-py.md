---
label: PUBLIC_INTERFACE
standing: user
why:
  - ../principles/the-program-is-the-reader.md
---

# `tea/tea.py` is what a program is written with, whole

A program names the library only through `tea/tea.py` (`from tea import
tea`; `tea.Machine`). A host, a test or a tool imports what else it
needs from the facade of the layer that defines it (`from tea.host.host
import Host`), or from a module that facade exports whole (`from
tea.host.testing import run`).

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize` unit 068,
> vetoable: "the module that defines it" became the layer's facade when
> `tea/` was cut into packages, one per layer (`python/README.md`).

> [!@bukzor] a6eaef15 line 516: "yes the {{package}}/{{package}}.py pattern,
> albeit novel, is self-consistent and i plan to use it as my pattern for
> denoting public api, as a more rational alternative to __init__.py
> without it, all callers need too much knowledge of internals, imo. plus
> i like how "tea.Machine" reads."
