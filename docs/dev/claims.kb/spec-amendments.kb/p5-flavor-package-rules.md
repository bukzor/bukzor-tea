---
label: P5_FLAVOR_RULES
standing: agent
why:
  - ../findings.kb/effect-plain-bundle.md
  - ../findings.kb/effect-a3-compiles.md
---

# P5 promises a plain bundle with no Effect code but does not say what the flavor package must do to keep it

P5 should add two rules for the flavor adapter package: it runs no Effect
code when it is imported, and its peer dependency range names one major
version of `effect`.

> [!DRAFT] agent-authored 2026-11-27, vetoable

P5 now reads, in part:

> Whether handlers are written with promises or with Effect is decided by
> which flavor adapter an application installs (for example
> `@bukzor/tea-effect`). [...] an application that skips the flavor adapter
> never loads Effect.

and the acceptance test requires "a bundle of the plain-handler build
contains no Effect code". The spike found the promise holds only on
condition ([bundle finding][b]). The plain bundle is 257 bytes, and a
barrel that re-exports both flavors still tree-shakes to 248, but one
module on the plain path that calls Effect at the top level
(`ManagedRuntime.make(...)`) makes it 56,754 bytes. So the guarantee needs
the flavor package to be separate and inert on import.

The second rule follows from the renames between Effect's major versions
([compile finding][v]): one source file cannot compile on both 3 and 4,
so a peer range spanning both would be false for one of them.

Proposed addition to P5:

> The flavor package is separate from every plain adapter, and importing
> it runs no Effect code: it makes no module-level use of Effect. Its peer
> dependency range names a single major version of `effect`.

[b]: ../findings.kb/effect-plain-bundle.md
[v]: ../findings.kb/effect-a3-compiles.md
