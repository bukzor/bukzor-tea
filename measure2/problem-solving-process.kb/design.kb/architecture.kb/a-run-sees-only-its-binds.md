---
label: RUN_BINDS
standing: user
why:
  - what-a-run-can-see.md
  - ../requirements.kb/independent-acceptance.md
authority:
  address: "25182370"
  words: "yes only bind the needed files"
  about: launching each headless run in a bwrap sandbox, where `~/.claude` must be visible for it to authenticate
---

# A run is launched in a sandbox that binds only the files it needs

What a run can read and write is decided by its launch, not its
instructions.

> [!@bukzor] 2026-12-13, 25182370, answering that a run could read
> other sessions' transcripts in `~/.claude` unless only the needed
> files are bound
>
> yes only bind the needed files.

> [!@bukzor] 2026-12-13, 25182370, answering that a later Claude Code
> needing a path the sandbox lacks fails loudly and at once
>
> As long as the error is early and clear (and we judge it "unlikely" a priori), it's fine.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: the unit
> building it is `measure2/process-cases.kb/2026-12-13-001-the-box.md`.
