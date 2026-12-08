---
managed-by: Skill(llm-subtask)
status: done
---

# Plan: the scorer in TypeScript, on basedpyright's evaluator

**Closed** 2026-12-08: commits 3884c3f to the close commit, `git log -- measure/`.
The handoff files are in that history (`git log -- measure/.claude/typescript.kb/`).
Criteria 1-5 hold: 66 trees compared, `names` differing only by the allowed
classes; `calibrate` 4 of 5 by `score`; `score` on `python/tea` 2 s,
deterministic; the Python scorer retired.

> [!DRAFT] agent-authored 2026-12-08 by the session `design-scorer`, which runs
> it; vetoable. The owner, 2026-12-07: "i'd want to use pyright for the core";
> "Why would we not be in typescript at that point?"; 2026-12-08: "i accept all
> recommendations tentatively, hereafter". The recommendation accepted: all of
> the scorer in TypeScript, in-process on basedpyright's `pyright-internal`,
> pinned; the Python scorer retired at parity.

**Goal:** `score`, `compare` and `calibrate` as today ([`../README.md`][model]),
in TypeScript over basedpyright's program, parse tree and evaluator; `names`
from the checker's declarations in place of `scorer/parts.py`'s resolver.

**Evidence:** two spikes on `python/tea`, in `trash/` (ignored by git):
`trash/basedpyright-spike/report.md` (the language server) and
`trash/pyright-core-spike/report.md` (in-process; `src/core.ts` is its code).

> [!@bukzor] 2026-12-08, on `python/tea`'s diagnostics comparison passing
> trivially (0 errors both ways): "you need to start making synthetic test
> cases, stored in a test/examples/ directory, that can be used for regression
> testing, and more efficient/useful for comparisons".
> Then: "use popperian scientific method to generate test/examples -- try
> your best to falsify the claims / in effect stressing the edges, corners of
> the design".
> Then: "also consider adding examples for prior weaknesses. if they're unlike
> the other exampoles, a subsection test/examples/regression/ may be
> appropriate".

**Done when:**

1. Every column but `names` equals the Python scorer's, part by part, on
   each package of `measure/test/examples/`, and on `python/tea` at HEAD and at
   each revision of the labelled pairs.
2. `names` differs from the Python scorer's only by edges the checker finds
   through types, by the subclass-reassignment edge, which names the base
   class's declaration (the coordinator's ruling, 2026-12-07), and by edges
   a case shows the Python's resolver misses: string annotations, type
   parameters' bounds, star imports (the coordinator, 2026-12-08, on 005's
   classes). A name in code the checker judges unreachable is a defect of
   the port (a reader reads a `not TYPE_CHECKING` branch): unit 007.
3. The properties hold as tests; `calibrate` ranks at least 4 of 5 rightly.
4. `score` on `python/tea` runs in seconds, deterministic; basedpyright is
   pinned, and its build fails loudly on a mismatch.
5. The Python scorer is gone; the README says how to run and check the new one.

## Waves

1. - [x] [001 foundation](typescript.kb/2026-12-08-001-foundation.md): the
         project, the pinned build of `pyright-internal`, a tree's program
2. Once 001 is accepted, in parallel:
   - [x] [002 parts](typescript.kb/2026-12-08-002-parts.md): parts, and the
         names each resolves, from the checker
   - [x] [003 columns](typescript.kb/2026-12-08-003-columns.md): components,
         paths and the columns, over pyright's parse tree
   - [x] [006 examples](typescript.kb/2026-12-08-006-examples.md): synthetic
         packages with their expected diagnostics and rows, for regression
         and for comparing the scorers
3. - [x] [004 commands](typescript.kb/2026-12-08-004-commands.md): trees,
         `score`, `compare`, `calibrate`, the properties
4. - [x] [005 parity](typescript.kb/2026-12-08-005-parity.md): criteria 1-3
         shown, then the Python scorer retired

5. - [x] [007 unreachable names](typescript.kb/2026-12-08-007-unreachable-names.md): a name in code the checker judges
         unreachable, resolved by scope

[model]: ../README.md
