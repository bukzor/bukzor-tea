# Closing the gaps

> [!@bukzor] 2026-12-02, sensatim: continue, in small steps.

> [!DRAFT] the route below is agent-authored 2026-12-02, vetoable.

The kernel builds, its laws are proved and tested. Three things are still owed
(`CLAUDE.md`, "Next steps"). The units run in sequence: they share
`docs/laws.md` and one build directory.

- [x] [prove `decEq_correct`](gaps.kb/2026-12-02-001-deceq-correct.md)
- [x] [state, test and prove the owed laws](gaps.kb/2026-12-02-002-owed-laws.md)
- [x] [`dropDeadReg`](gaps.kb/2026-12-02-003-drop-dead-reg.md)
- [ ] [`minimize`](gaps.kb/2026-12-02-004-minimize.md)

Both passes take the cheap road to soundness that `decEq_correct` opened: an
untrusted rewrite, kept only where `decEq` confirms it. A direct proof of the
rewrite can replace the check later without changing the pass's type.

## Success criteria

- `lake build` and `lake test` pass on the pinned toolchain.
- Every `sorry` that remains is named in `CLAUDE.md` with its obstacle.
- Every law's status in `docs/laws.md` matches what was run.
- `prettier --prose-wrap always --check` passes on every `.md` here.

## Record

Closed 2026-12-02 on the user's review. Commits `c4fea8e..9eab663`; the handoff
files are in `git log -- gaps.kb/`.
