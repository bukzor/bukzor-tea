# Four suggestions, where a suggested course differs from the plan of record

From the session `python-formalized-for-tea`, 2026-12-07, at the owner's
request: "does this match the plan of record? if not, send suggestions and
rationale to mvc-boss". For the coordinator. **Standing: this session's
suggestions**; none is ruled, and none asks for a change before unit 040
reports.

The plan of record read: `../../../rationalize.md` and
`../../../todo.md` at `ed35c61`, unit 040's brief, the composition plan
(`../../../todo.kb/2026-12-07-000-Composition-is-an-operation.md`), the
formalization todo, and the repo's `.claude/todo.md`.

## What matches

- Units 039 and 040 finish first, and 040's report goes to the owner for a
  ruling on "an event is its own class, with no mapper".
- The formalization starts only once the Python is handed over, and the
  coordinator turns the handoff into units.

## What differs

1. **The kernel is read before the operation is designed.** The plan designs
   the operation from the owner's ruling, rewrites `Canvas`, and states the
   congruence last, "for the formalization". Unit 040's required reading
   names no kernel file. Suggested: between the ruling and the design, the
   surviving option is set beside `docs/dev/mealy-kernel/Mealy/Machine.lean`
   (`seq`, `par`, `loopD`, each with its congruence proved), and the
   congruence becomes a criterion of the design in place of its last step.
   Why: an operation defined as one of the kernel's has its law by
   inheritance; one designed in the Python alone may read well and have no
   clean law, which is then found after `Canvas` and the spec are rewritten.
   This reads the Lean and builds none of it, so the owner's order (the
   Python first) stands. The kernel session or this one can do it, as a note
   to the plan.
2. **The handoff carries a fresh formalization, in place of the one on
   file.** The plan hands over a list of changes against the old design, and
   cites this session's ledger, which was read at `1181abd` and is stale on
   the pump, subscriptions and the host. Suggested: when a cold review after
   composition finds nothing, one `/formalize` pass of the Python as it then
   stands, replacing `000-the-python-formalized.md`, and none before. Why: a
   list of changes says what moved; the kernel session needs what is, with
   each claim's "stale when". And the ledger on file went stale within the
   hour it was written, since units land faster than a pass takes.
3. **That pass is run twice, blind, and reconciled.** Not in the plan.
   Why: it becomes the brief `Tea/` is replaced from, and the formalize
   skill's own rule is that a self-checked account can be wrong and
   consistent. The first pass here carried two reductions the owner then
   refuted (`LEVEL_BESIDE_EVENT`, `REGISTER_PER_SOURCE`).
4. **Counter-plus-HTTP is the composition's acceptance test.** The repo's
   todo lists it unordered. Suggested: built after the operation is designed,
   and named in the composition plan's Success Criteria. Why: its causes have
   results, so it meets what the two askers probe as a toy, in a program the
   owner already asked for.
