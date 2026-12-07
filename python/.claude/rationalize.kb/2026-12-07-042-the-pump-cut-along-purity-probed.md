---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/postbox/from/gmvc-layers/000-cut-the-pump-along-purity.md # the suggestion: this unit's brief, all of it
  - python/.claude/postbox/from/generalized-mvc-boss/000-on-cutting-the-pump-along-purity.md # the coordinator's recommendation, and its answers to "what the owner would rule"
  - python/.claude/rationalize.md # the owner's rulings; criteria; "For the owner"
  - python/tea/pump.py
  - python/tea/loop.py
  - python/tea/host.py
  - python/tea/machine.py
  - python/tea/monitor.py
  - python/tea/pump_test.py
  - spec/README.md # The loop; The pump
  - python/.claude/rationalize.kb/2026-12-07-040-two-askers-probed.md # its Final report: `Par`'s host rule
  - docs/dev/mealy-kernel/docs/tea-par.md # sections 1 and 2 only; read only
---

# The pump cut along purity, probed

**Parent:** [the plan](../rationalize.md) (forty-second)

## Problem Statement

The owner asked another session, 2026-12-07: "Do we have an implementation
of the formally-defined pump? That's the thing to measure, i'd think, as
long as we have some confidence the optimized, less-formal pump is
comparable (wanted: proof, or something, probably later)". And, 2026-12-06:
"at the formal desciption, yes, the state is fully in the program, if you
include any/all subscription machines. the state held by the pump is an
optimization to simulate those machines that 'would be' part of the
program".

The tree holds no such thing: `Pump.take` is the definition, written between
the queue, re-entry, failure, `apply` and performing. The session
`gmvc-layers` suggests keeping one implementation and cutting it where it
stops being pure: a pure turn, and a shell. The coordinator recommends
probing it before composition is built. This unit is that probe. It changes
nothing under `python/` or `spec/`: copy the tree into `trash/042/base/` and
work on copies beside it.

Build the cut, in at least these two forms, each a runnable tree that passes
the checks with the traces under `spec/` byte-equal:

- **A.** The turn is a function: handed the program's state, the machine of
  each held subscription and one event, it gives each message's (state,
  output) in order as they are asked for, and then the machines. The shell
  takes each and performs it before asking for the next (unit 038's failure
  rule needs that grain: its test must pass unchanged).
- **B.** The turn is a mealy machine over raw events, whose state is the
  program's with its subscriptions' machines (the owner's formal
  description; what `Reference` was, units 022 to 031: `git show
  13f32f8^:python/tea/reference.py`). Say whether a monitor then wraps it as
  it wraps any machine, and what becomes of the grain: a mealy step gives
  all of an event's outputs at once, so say exactly what 038's rule and
  pump rule 3's order (the world brought to a call's levels before what the
  call caused is performed) cost or need in this form.

For each, and for today's tree as the third column:

- Where each of the pump's five rules, "held is one rule", and the failure
  rule lives, and whether it is stated once.
- Where a changed view or changed sources become a cause (`Hold`, `Show`):
  in the shell, or as a small machine of its own between turn and shell (the
  coordinator's suggestion: for outputs what `Sampled` is for inputs). Build
  the small machine in one of the trees if it is cheap, and say whether
  "level" then goes from the pump's words.
- Whether `loop.step` survives.
- `pump_test.py` split: how many of its tests run with no host, and whether
  each reads better so. Split it in the tree you would recommend.
- Lines, by module, outside tests; and whether `ask.py`, `canvas.py` and a
  host's author's view (`host.py`) read the same, better or worse.
- Where 040's host rule for `Par` (what follows a placed cause is given in
  its place) would be written: the turn or the shell. Do not build `Par`.
- What the formalization would mirror: the function or machine a law is
  stated of, in one paragraph, against `tea-par.md`'s encoding.

The suggestion's own disconfirmer: a form that cannot keep 038's failure
test and the rule-3 order test passing is refuted; say so plainly.

This goes to the owner for a ruling. Final report, for them: a table (today,
A, B) over the rows above; your recommendation in three sentences, which may
be "leave it"; what you could not settle. At most 100 lines.

**Scope (only these files):** this file; `trash/042/**` (untracked).

## Steps

- [x] Read the brief, its required reading, and `13f32f8^:python/tea/reference.py`.
- [x] `trash/042/base/`: `python/` and `spec/` at `a175b1f`; checks pass (47).
- [x] `trash/042/A/`: the turn a function (`tea/turn.py`), its grain the
      message. Checks pass (47); traces byte-equal.
- [x] `trash/042/B/`: the turn a mealy machine over raw events (`tea/run.py`),
      and `Changes` (`tea/changes.py`), the small machine that makes causes of
      changed outputs. Checks pass; traces byte-equal.
- [x] `trash/042/grain.py`, output in `grain.out`: the one place A and B differ.
- [x] `pump_test.py` split in B: `run_test.py`, `changes_test.py`, `pump_test.py`.
- [x] Measured; the table; the report.

## Decisions

- A's turn is a generator: it yields each call's `(state, output)`, then
  `Kept(machines)`. A generator's return value would reach the shell only as
  `StopIteration.value`, which is typed `Any`.
- B's `Run` is a `Mealy[Output]`, not a tea `Machine`. As a tea machine its view
  and subscriptions would be unused: it takes every event. Its causes would be
  either outputs, and "a run causes outputs" is false, or flattened causes,
  which lose rule 3's per-call order.
- B's split drops one case, "the same, its events given together". Without a
  host it is the "held or dropped" case again, with a different reading. Its
  point, the host's reading before every event, is a case that stays in
  `pump_test.py`.
- `FirstDoubled` moves into `fixtures.py`, because both halves of the split use it.

## Open Questions

1. 038's state rule at event grain (below): the owner's to rule.
2. Should a `Mealy` have a monitor of its own, so a `Run` can be recorded?
   I did not build one.

## Final report

Checks: base, A and B each pass basedpyright, ruff and pytest (47, 47 and 46;
B's split drops one case). `traces.py` rewrites `spec/` byte-equal in A and B.
The wire is unchanged.

**Neither form is refuted.** In both, 038's failure test and the rule-3 order
test pass unchanged. 038's test does not pin the state rule, though.
`grain.py` does: one event gives two messages, and the failure falls after the
first. In base and A, the program is given 1 message and `Double` is performed.
In B: a performer raising → 2 given, the run at the event's end; the program
raising → 1 given, nothing performed. B's rule becomes "a failure leaves the run
where its last step that returned left it, at a whole event". That is
all-or-nothing on the program's side. It is a rewording of a [!DRAFT] (For the
owner, 8), not of the owner's ruling. Rule 3's order costs B nothing: the shell
calls `Changes` once per output, before that output's causes.

Nothing performed within a turn reaches the turn, because a performer reaches
the pump only by `append`. So a lazy turn and an eager one differ only under
failure.

| row                         | today                           | A (function)                    | B (mealy machine)                                     |
| --------------------------- | ------------------------------- | ------------------------------- | ----------------------------------------------------- |
| rule 1                      | `Pump.append`                   | same                            | same                                                  |
| rules 2, 5; held            | `Pump.take`                     | `turn()`, pure                  | `Run.step`, pure                                      |
| rule 3                      | `Pump.apply`, called twice      | same                            | what: `Changes.step`; when: `Pump.take`/`drain`       |
| rule 4                      | `Pump.take`                     | `Pump.take`                     | `Pump.take`                                           |
| failure                     | `Pump.drain`                    | same, per message               | same, per event                                       |
| each stated once            | yes                             | yes                             | yes                                                   |
| Hold/Show made              | shell                           | shell                           | `Changes`, between; "level" leaves `tea/` (today 3, A 4) |
| `loop.step`                 | the call                        | survives                        | survives: the per-message call the traces rest on     |
| pump tests runnable hostless | 0 of 18                        | 10, each needing a driver that threads `turn`'s state | 10 of 17, built (8 run, 2 changes)                    |
| lines: pump/loop/new/host   | 141/30/–/159 = 330              | 134/30/61/159 = 384             | 98/30/67+67/160 = 422                                 |
| ask, canvas, host's author  | –                               | unchanged                       | unchanged; `host.py` imports `Hold`, `Show` from `changes` |
| 040's `Par` host rule       | host (the give path)            | host                            | host: no turn sees a result until it is an event      |

The hostless tests read better. Each one states the exact stream the turn sees,
readings included, which is the point of held and of rule 5. The
"taken up at a reading" test shows this most. `changes_test.py` needs no
program, so `Switch` goes. The seven host tests that stay are about the queue,
the readings, rule 3 and failure, and each of them needs the host.

**What the formalization mirrors.** B's `Run(program)`: a mealy machine over
events whose output is the list of the program's per-call `Output`s. At each
event, the held subscriptions' machines step; the program is given, by
`tea-par.md`'s lifted step, each message that is given once and still held; its
subscriptions, fed back, pick the next machines. That is the kernel's delayed
feedback (`loopD`), not a static `par`, because the set of machines changes.
Then `Changes` is a mealy machine over outputs, and `Changes ∘ flatten ∘ Run` is
the whole pure pump: events in, causes out. The congruence would be "if a ≈ a'
then Run(a) ≈ Run(a')", where ≈ is `tea-par.md`'s, since `Run` touches the
program only through its four functions. That is unproven. A's generator would
be formalized as this same list-valued function: its laziness has no meaning in
the Lean.

**Recommendation.** Land B: `Run` is the formal description the owner stated,
runnable and testable with no host, and the pump becomes a queue, failure and
performing. Its one cost is 038's state rule moving from the message to the
event, which I judge simpler. If the owner wants the message grain kept, land
A instead, which gets rules 2 and 5 and held out of the pump but leaves the
tests hosted.

**Not settled.**
1. The 038 rewording above, the owner's to rule.
2. A monitor of a `Run`, which would need a `Mealy` monitor; unbuilt.
3. `Run.latest` carries the last call's `caused`, which nothing reads. Holding
   only the subscriptions and the view would remove it.
4. `Changes` and `Since` duplicate a step; one class with an optional
   last-given would be shorter.
5. If B lands, `spec/README.md` is owed: rules 2 and 5 cite `run.py`, rule 3
   cites `Changes`, and the failure rule moves to event grain. The rule-3 test's
   name still says "levels".
