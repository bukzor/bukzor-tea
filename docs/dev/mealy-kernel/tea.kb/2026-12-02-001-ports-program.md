---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - tea.kb/CLAUDE.md
  - tea.md
  - CLAUDE.md
  - Mealy/Machine.lean
  - ../../../spec/README.md
  - ../../../spec/canvas/README.md
  - ../../../spec/ask/README.md
  - ../subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md
---

# Ports, a TEA program, and both examples

**Parent:** <../tea.md>

## Problem Statement

Start the `Tea` library: the spec's "ports" and "a TEA program" depths, typed,
each as a function into `Machine`, with the canvas and the asker defined as
programs. The loop (`Reply`, tags, `pending`) is the next unit's; build nothing
of it. `Data`, routes as strings and JSON are the last unit's; nothing here
mentions them.

One commit each, every one leaving `lake build` and `lake test` passing with no
`sorry`:

1. `lakefile.toml`: a `Tea` library, built by default. `Tea.lean` as its root.
2. `Tea/Ports.lean`. A ports machine over types `Msg`, `Level`, `Cmd`, `View`: a
   state type, `init : State × List Cmd`,
   `step : State → Msg → Level → State × List Cmd`, and
   `view : State → Level → View` (all level-outputs as one value). Its function
   into `Machine (Option Msg × Level) (List Cmd × View)` is the spec's four
   steps without `Reply` and tags: the machine's state is the program's state
   with the unsent commands of `init`, which leave on the first tick ahead of
   that tick's own. Prove: a tick with no message, once nothing is unsent,
   changes no state and sends nothing.
3. `Tea/Program.lean`. A TEA program: `init`, `update`, `subscriptions`, `view`,
   where a command is a request with an optional reply route, and a field says
   which message a reply on a route becomes (the typed form of the spec's
   `Msg(reply, outcome)`; the next unit's loop consumes it). Its function into
   ports, whose `View` is the pair of `subscriptions` and `view`. TEA proper is
   the case whose `Level` is `Unit`; say so in a docstring.
4. `Tea/Canvas.lean`: the canvas of `spec/canvas/README.md`, with its own types
   (four keys, an integer clock, no command type that can be inhabited, a view
   of `time` and `help`). An `example` by `decide` or `rfl` that its machine,
   run on the thirteen arrivals and clock readings of the hand-written table,
   gives that table's `S` and `view.time` and `help` columns.
5. `Tea/Ask.lean`: the asker of `spec/ask/README.md`. At this depth there are no
   tags or replies, so check `update` and the first tick: an `example` that the
   machine run on two `/ask` messages and one `/answer` message sends the
   commands the table's first rows list (without tags), in order, and totals the
   answer.
6. `docs/tea.md`, new, for a reader who does not read Lean: one line per
   definition of the library, saying which paragraph of `spec/README.md` it is,
   and one line per theorem or checked example saying in plain words what it
   shows. Add `Tea` to `docs/project-factorization.md`, and a claim to
   `claims.md` for what now exists.

Where the spec and this brief disagree, the spec wins; say so in Decisions.
Where the spec is silent or wrong, do not patch it (it is another agent's file):
record it in Open Questions.

**Check:** `lake build` and `lake test` pass, no `sorry`, no warning.

**Scope (only these files):** `lakefile.toml`, `Tea.lean`, `Tea/*.lean`,
`docs/tea.md`, `docs/project-factorization.md`, `claims.md`, this file.

## Steps

- [x] 1. `lakefile.toml`: the `Tea` library, `Tea.lean` its root
- [x] 2. `Tea/Ports.lean`, with `toMachine_step_none`
- [x] 3. `Tea/Program.lean`
- [x] 4. `Tea/Canvas.lean`, with the hand-written table checked
- [x] 5. `Tea/Ask.lean`, with the first rows checked
- [x] 6. `docs/tea.md`, `docs/project-factorization.md`, `claims.md`

## Decisions

- `Program` has seven type parameters: `Msg`, `Level`, `Req` (a command's
  request), `Route` (its reply route), `Outcome` (a reply's value), `Subs`,
  `View`. `onReply : Route → Outcome → Msg` is the typed `Msg(reply, outcome)`;
  routes and outcomes are separate types so the next unit's `pending` can hold a
  route without a value. `State` is a field, as in `Machine`, not a parameter.
- `Ports` imports only `Mealy.Machine`; nothing here needs `MachineLaws`.
- Canvas types: the level-input is `Int` (`now`), not a `{now}` record;
  `subscriptions` is `List Subscription` with one constructor, `frames`, so its
  values are exactly the spec's `[]` and `["frames"]`. Its example compares
  whole outputs, so it also checks that every `edge_out` is `[]`. Mutating one
  expected value makes `decide` fail (checked in `trash/tea/`).
- Asker types: `Level = Unit`, `Outcome = Int`, one `Route` (`answer`),
  `subscriptions : List Empty` (always `[]`). Its example's third message is
  `program.onReply .answer 14`, the message the table's line 3 reply becomes, so
  `onReply` is checked too.
- No point where the spec and the brief disagree was found.

## Open Questions

- The spec's "Given any other message, `update` returns its state and no
  commands" has no typed counterpart here: the message type is what a program
  accepts. It returns at the `Data` decoder of the last unit.
- `../CLAUDE.md` "Current state" still describes `MealyKernel.lean` and no
  `lakefile.toml`; it is the coordinator's file, so it is unchanged.

## Final report

All six steps done, one commit each, no `sorry`, no axiom.

- Checks, Lean 4.36.0, 2026-12-02: `lake build` passes with no warning (after
  deleting `Tea`'s build outputs, so every `Tea` module was rebuilt);
  `lake test` passes. `#print axioms` (`trash/tea/AskAxioms.lean`,
  `trash/tea/CanvasAxioms.lean`, each example restated as a theorem):
  `toMachine_step_none`, the canvas table and the asker rows depend on no
  axioms.
- Results: `Tea/Ports.lean` (`toMachine_step_none`, by `rfl`),
  `Tea/Program.lean`, `Tea/Canvas.lean` and `Tea/Ask.lean` (examples by
  `decide`); `docs/tea.md`; `Tea` in `docs/project-factorization.md`; claim
  TEA_PROGRAM in `claims.md`.
- Deviations: none from the brief. `Tea` imports `Mealy.Machine` only, a subset
  of what `../tea.md` allows.
