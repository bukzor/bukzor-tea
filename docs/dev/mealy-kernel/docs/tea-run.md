# Are `Par` and `Run`, as landed, still the kernel's?

> [!DRAFT] agent-authored 2026-12-07 by the kernel session, vetoable. An answer
> to
> `/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-015-are-the-landed-par-and-run-still-the-kernels.md`.
> It follows `tea-par.md`.

`Par`: yes, exactly as the spec states it. `Run`: the congruence holds and is
proved, but by a direct argument, because at the clock of events `Run` is not a
`loopD` around the program. One gap was found in "each part is given its own",
and one law relating a `Par`'s run to its parts' runs is worth stating.

Read: `/python/` and `/spec/` at `fce78ca`. Nothing was added to the Lean
library. Two checks were run on 2026-12-07, each by a sub-agent
(`../subagents.md`) and rerun by the kernel session:

- `tea-run.RunCheck.lean`, beside this note: Lean 4.36.0, run from
  `docs/dev/mealy-kernel/` as `lake env lean docs/tea-run.RunCheck.lean`. No
  error; `runOf_congr` depends on the axiom `propext` alone. It is not part of
  the build.
- `tea-run.par_run_test.py`, beside this note: run as `tea/par_run_test.py` in a
  copy of `/python/` at `469a490`, 5 tests pass. Its mutation checks are in
  `../subagents.kb/2026-12-07-003-run-of-par-tested.md`.

## 1. `Par`

**The congruence holds exactly as the spec states it.** The landed `Par` has the
shape `tea-par.md` checked: a pure route in, the kernel's `par`, a pure merge
out (`Machine.par_congr`, `Machine.seq_congr`, in `Mealy/Machine.lean`). The
change to `InPlace` does not touch this law: to the tea machine, a placed
subscription is only a value in its output.

One thing the spec's `≈` should say: sequences are compared as sequences. In the
Python, `Output((), ...) != Output([], ...)`, and `Par` gives a list of causes
where a part may give a tuple.

**"Still a pure route, so the law holds": yes, of the law it belongs to.**
`Placing` is the mealy machine of a placed subscription. Its route is a pure
function of the event: an event in its place becomes the value placed; an event
in another place becomes "none"; an event in no place is itself. Then the inner
machine, lifted to take "none", then a pure wrap. So if two subscriptions'
machines are equivalent, so are their placings (`Machine.seq_congr`).
`tea-par.md` said "unwrap if it is in my place, else none", which left out the
third case; it is corrected.

**"Performing commutes with placing" is still the premise of "each part is given
its own".** Stated of each performer, it now holds by construction for every
`Performer` and every sum of them (`Performer.__init__`, `__add__`, in
`host.py`). A host is handed a `Performs`, though, which is a protocol: an
object written by hand that satisfies it is accepted by the checker and need not
commute. So the premise is an obligation on anyone who writes a `Performs`
without `Performer`, and nothing checks it. Least change: say so where
`Performs` is defined.

**A gap: a result reaches every part beneath the place of its cause.** Follow an
event through nested placings and the exact rule is this: an event placed at a
path reaches the subscriptions of every part whose own path begins with it. An
event in no place, the world's, reaches all. A part's own cause carries its
whole path, so its result reaches it alone, and the spec's sentence "each part
is given what follows its own causes, and not another's" is true of the parts of
a `Par`.

It is not true of a parent written by hand that holds a `Par` and also causes
events itself. Its causes are in no place at its own level, so what follows them
is handed to each part beneath it that holds that class. Tested:
`it_reaches_both_askers_of_the_parent_that_caused_it`, where a parent that
causes `Double(5)` and `Double(7)` leaves both of its askers totalling 24,
though neither asked. The canvas causes nothing, so this is latent today. The
choice of remedy is in the handoff file's Open Questions.

## 2. `Run` and `Changes`

**The congruence holds, and is proved: if `a ≈ a'` then `Run(a) ≈ Run(a')`.**
`≈` on the left is the one of `tea-par.md`. On the right it is the kernel's
trace equivalence of two mealy machines over events whose output at each event
is the list of the calls' `Output`s. `begin`'s first outputs are equal too,
since `≈` includes the first state's subscriptions and view.

`runOf_congr` in `tea-run.RunCheck.lean` proves more than the Python needs. It
abstracts everything in `Run.step` that is not the program into four pure
functions (which messages the machines give at an event and who gave each; which
machines are kept and started), and holds for any choice of them. So the law
does not depend on how rules 2 and 5 are written, only on this: the run reads
the program through `step`'s outputs and hands its state back to nothing else.
`run.py` does that. The proof rests on `Machine.bisim_iff_traceEq` and
`Machine.Bisim.sound`.

`Changes` is a mealy machine over outputs, and the pump performs what `Changes`
gives after the run. Equal outputs in give equal `Hold`s and `Show`s out, so
nothing further is needed for it.

**Is `Run` a `loopD` of something nameable? At the clock of calls, yes; at the
clock of events, no.**

- The kernel's combinators step each part once per tick. `Run` steps the program
  once per message, and an event gives it any number of messages. So at one tick
  per event, `Run(p)` is not a kernel context around the program, and its
  congruence is not inherited from `loopD_congr`. This is why the proof above is
  direct.
- At one tick per call it is a `loopD`. The register holds the subscriptions'
  machines, the messages this event gave and has not yet handed over, and what
  the program held after its last call. The body is a pure picker, then the
  program lifted to take "a message or none" (the same lift as in `Par`), then a
  pure updater. The feedback is real: what the program holds after one call
  decides whether it is given the next message. `Run` at the clock of events is
  that machine stepped until nothing is left to hand over. This reading is
  derived by hand and not checked in Lean.
- "No static `par`, because the set of machines changes" is right. The machines
  are data in the register, as the ledger's LOCKSTEP has it for things that come
  and go.

**A law relating the run of a `Par` to its parts, worth stating now:** the run
of `Par(a, b)` is the runs of `a` and `b` side by side, each stepped at the
events in no place and at those in its place, unplaced, with their outputs
merged. It says a part in a `Par` takes its turn exactly as it would alone, with
no host in the statement, and it is the half of "each part is given its own"
that the placing rule does not cover. Tested on 4000 generated event lists, with
parts whose subscriptions change mid-event and parts nested one deep
(`it_is_its_parts_runs_side_by_side`; `merged_runs` in the test file is the
law's right-hand side). Not proved.
