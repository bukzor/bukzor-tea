# `Tea/` follows the Python

> [!DRAFT] agent-authored 2026-12-08 by the kernel session, vetoable. The work
> is the bridge plan's unit 023,
> `/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-023-tea-follows-the-python.md`;
> this file is how the kernel session carries it out.

The Python settled on 2026-12-07, and `/docs/dev/formalization.md` is the
account of it that the Lean is to state: its LEAN_OWES lists what. `Tea/` is
written anew from that account (`docs/decisions.md`, D-019). The kernel session
writes each definition and each theorem's statement; a sub-agent proves. Units
are handoff files in `subagents.kb/`.

## Stage 1: what does not turn on places

- [ ] [remove the library of the 2026-12-04 design](subagents.kb/2026-12-08-009-old-tea-removed.md)
- [ ] the definitions: `opt` and `each` in `Mealy/`; the tea machine with `obs`,
      a subscription's machine, `Run`, `Changes` in `Tea/` (the kernel session)
- [ ] `opt` and `each` are congruences
- [ ] EQUIV: the spec's two clauses say `obs a ≈ obs b`
- [ ] RUN_CONGR and FILTER, moved in from the scratch files
- [ ] THINNING, proved
- [ ] RUN_TERM, proved or shown false
- [ ] `docs/tea.md`: each theorem the account cites, in the spec's words, with
      its file, name and axioms

## Stage 2: places

Waits for the coordinator's word that the Python has landed `MachinePair` and
the row. `MachinePair` and the row; PAR_TERM, PAR_CONGR and VIEW_MAP moved in;
PAR_RUN proved.

## Stage 3: the traces

The programs in Lean, the wire, and replay of every file under
`/spec/*/traces/`, by `lake test`.

## Success criteria

- At the end of each stage, `lake build` and `lake test` pass on the pinned
  toolchain, with no `sorry`.
- `docs/tea.md` gives, for each theorem the account cites, its statement in the
  spec's words and the output of `#print axioms`.
- `CLAUDE.md`, `claims.md` and `docs/laws.md` say what was run.
