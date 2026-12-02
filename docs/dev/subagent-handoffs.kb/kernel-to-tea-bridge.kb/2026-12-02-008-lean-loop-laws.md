---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-machine-discussion/tea.md # your plan: this is its third line
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md # change 3, and "To prove"
---

# Lean: the loop as combinators around the program, and its invariants

**Parent:** [the bridge plan][plan] (wave 2, the kernel session's third of four)

## Problem Statement

Your second unit is accepted as built: `lake build` and `lake test` rerun clean,
and `Loop.step` read against the spec's four steps. Of its open questions, the
tag's bounds were already in `spec/trace.schema.json` and are now in the prose
too; the other two stand as you chose.

This is the third line of your plan, as your review set it out: the loop as rung
1's combinators around the program's machine, proved `≈` to `Loop.step`, so that
programs that are `≈` have loops that are `≈`; and the invariants you listed.

One of those invariants now carries more weight. The TypeScript binding's
mutation run left one survivor: a loop that delivers an unowed reply, on a route
the program ignores, passes every trace, because a trace compares outputs only.
"A reply is dropped exactly when its tag is not pending" is therefore something
only your proof establishes; no replay can. If it is cheap, say in your docs for
the owner what the traces cannot see and the proofs do.

Of the factorization and the invariants, which the bridge needs is your call. If
one costs far more than it buys before the exporter exists, say so and put the
exporter first: the trace files are what the plan's success criteria name.

**Checks:** `lake build` and `lake test`, clean, with no `sorry`.

**Scope (only these files):** `docs/dev/mealy-machine-discussion/` (yours
already), and this file's sections below.

## Steps

- [x] Briefed and ran one sub-agent; its brief and record are
      `docs/dev/mealy-machine-discussion/tea.kb/2026-12-02-003-loop-laws.md`.
- [x] Reviewed its report and commits; reran `lake build` and `lake test`.

## Decisions

- Proofs before the exporter: all five items closed in one sitting, so nothing
  was traded away.
- Ordered by worth, with the fact no trace can see first.
- Congruence goes by the factorization, as the review proposed: the direct
  bisimulation needed the same per-step correspondence and was no shorter.
- Congruence's hypothesis is `≈` of the two programs' ports machines **and**
  equal `onReply`. `onReply` sits in step 1, in front of the program's machine,
  so `≈` of the ports machines alone cannot see it.

## Open Questions

- None.

## Final report

- Checks, rerun by the kernel session, Lean 4.36.0, 2026-12-02: `lake build`
  passes with no warning and no `sorry`; `lake test` passes.
- Six commits, `3e28da2` to `84ff97a`, in `Tea/LoopLaws.lean`. `Tea/Loop.lean`
  is unchanged.
- Proved, in plain words (`docs/dev/mealy-machine-discussion/docs/tea.md` has a
  line per theorem and a section "What the traces cannot see"):
  - A reply whose tag is not pending is exactly a tick with no arrival: the
    program's state is untouched and `update` is not called
    (`step_reply_unowed`). This is the TypeScript mutation run's survivor.
  - A reply whose tag is pending calls `update` with exactly `onReply` of that
    tag's route and the outcome, and the tag then leaves `pending`, so it is
    delivered at most once (`step_reply_owed`, `step_reply_owed_settles`).
  - Over any run from `start` the tags sent are 0, 1, 2 and so on, with no gap
    or repeat (`run_tags`); every pending tag is below `next_tag` and none
    occurs twice (`states_wellTagged`).
  - A tick with no arrival, once `init`'s commands have left, changes no state
    and sends nothing, and removing such a tick from a run changes no other line
    (`step_none_idle`, `run_eraseIdx_none`).
  - The loop is `loopD` around `arr resolve ⟫ (program ∥ id) ⟫ arr send`, with
    `next_tag` and `pending` as the register (`machine_traceEq_around`); so
    programs whose machines are `≈` and whose `onReply` agree have loops that
    are `≈` (`machine_congr`).
- Two statements came out narrower than the review's wording, both honestly:
  "pending unchanged" on an unowed reply holds once nothing is unsent (the first
  tick moves `init`'s commands into `pending`), and "the tag leaves `pending`"
  needs the tag below `next_tag`, which every reachable state gives.
- The sub-agent reports no theorem uses `sorryAx`; not rerun here. It made one
  early edit by script, not by the Edit tool, and said so.
- To remove or simplify: nothing found.

[plan]: ../kernel-to-tea-bridge.md
