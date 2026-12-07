# Does thinning hold through places, and do the fixed sentences say what is true?

> [!DRAFT] agent-authored 2026-12-07 by the kernel session, vetoable. An answer
> to
> `/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-07-016-does-thinning-hold-through-places.md`.
> It follows `tea-run.md`.

The general premise is true and its lemma is proved. Three sentences are not
true as written, each shown by a test: the thinning owed for `Sampled`, the
premise for a source that is a place class, and "performing commutes with
placing" where a module keeps a `give`. The last corrects `tea-run.md`.

Read: `/python/` and `/spec/` at `a6c0bbb`. Nothing was added to the Lean
library. Two checks were run on 2026-12-07, each by a sub-agent
(`../subagents.md`) and rerun by the kernel session:

- `tea-thinning.SkipCheck.lean`, beside this note: Lean 4.36.0, run from
  `docs/dev/mealy-kernel/` as `lake env lean docs/tea-thinning.SkipCheck.lean`.
  No error; `run_filter` depends on the axiom `propext` alone. Not in the build.
- `tea-thinning.faults_test.py`, beside this note: run as `tea/faults_test.py`
  in a copy of `/python/` at `0874f35`, 4 tests pass. Each asserts the fault it
  observed.

## 1. Thinning

**The premise is true as now stated, with one exception.** "At an event of none
of its sources, the machine gives nothing and keeps its state", where an event
of a source is an instance of it in no place or in places at any depth:

- `Each` and `Sampled`: an event that is not of their classes at any depth is
  not of them in no place, which is all their machines test.
- `InPlace(place, s)`, at any nesting, by induction: an event in another place
  gives nothing; an event in its place or in no place is handed on, and is of a
  source of `s` at any depth exactly when what is handed on is.
- "Keeps its state" holds as behaviour, not as `==`: `InPlace(place, s)` steps
  to a `Placing(place, s)` at its first event of any kind, a different value
  that gives the same from there on. Nothing compares the two.
- The exception: a source that is itself a place class. `Each(First)` gives at
  `First(Tick(1))`, which is an event of no source, since the places are
  stripped before the class is tested
  (`it_gives_at_an_event_that_is_of_no_source`). Least change: say a source is
  never a place class.

**What the premise licenses is proved.** `run_filter`: a machine that gives
nothing and keeps its state at every event outside a set gives the same messages
when stepped at the events inside it alone. So a binding may step a
subscription's machine at its sources' events alone, read at any depth.

**The lemma owed for `Sampled` (the spec's owed item 1) does not survive as
worded.** It thins a stream by dropping readings of `D` that are not the latest
before an event of `X`. With "of `D`" now read at any depth, a placed reading
counts as the latest, and the reading the subscription actually sees may be
dropped. `Sampled(Time, at=Tick)` gives `Sample(time(3), Tick(1))` at
`time(3), First(time(9)), Tick(1)`, and nothing at its thinning
`First(time(9)), Tick(1)`
(`it_loses_the_sample_when_a_placed_reading_is_thinned_for`); the same for one
in a place (`it_loses_the_sample_in_a_place_too`). Its test draws only the
streams a host gives, which hold no placed reading, so it passes.

It survives in this form, for `Sampled(D, at=X)` in places at any depth: keep
every event that is not a reading of `D` in no place; of the readings of `D` in
no place, keep at least the latest before each event of `X`, `X` read at any
depth. The reason: what a placed subscription is handed of the thinned stream is
then a thinning, in the original sense, of what it is handed of the whole. This
is what a host needs, since the world's readings are in no place. Derived by
hand, not tested.

## 2. Each part is given its own

The sentence: "each part is given what follows its own causes and no other
part's; and, where no parent above it causes events of its own, nothing that
follows any cause but its own."

- **The condition is enough.** What follows a cause placed at a path reaches a
  part exactly when one of the two paths begins the other. Rule out the parents
  above, and what is left is the part's own causes and those of the parts inside
  it, which are its own.
- **The first half is false where the parent above is itself a part.** In
  `Par(p, z)`, with `p` a parent written by hand that causes events and holds
  `Par(a, b)`, `a` is given what follows `p`'s causes, and `p` is another part.
  Least change: "no part's beside it", for "no other part's".
- **Events of the world** are outside the sentence, which speaks of what follows
  a cause. The sentence before it in the spec says they reach every part that
  holds their class.
- **Both halves rest on the premise of answer 3**, which is narrower than the
  spec says.

## 3. The host's two performers

Performing commutes with placing is asked of the program's performer alone. The
world's is handed only `Hold` and `Show`, which are never placed. What must hold
of the world's is something else: the events it gives are in no place, its
readings among them. The thinning of answer 1 depends on that.

**The rule does not hold by construction, as `tea-run.md` said and the spec now
says.** `Performer` places whatever a module gives through the `give` it was
handed with a cause. That is the rule only if the module gives what follows each
cause through that cause's `give`. A module that keeps one `give` and gives
later results through it puts them in the wrong place: with a doubler that keeps
its first, `Par(Asker(), Asker())` given `First(Ask(5))` then `Second(Ask(7))`
shows totals 24 and 0, where the library's doubler shows 10 and 14
(`it_gives_each_result_in_the_first_causes_place`). A sync module cannot do
this; one that answers later, or in batches, can. Least change: the spec and
`Performer` say that a module gives what follows a cause through the `give`
handed with it, and that nothing checks it.

## 4. The review's items 2 to 4

- **Item 2** (`≈` is by `==`; "records" dropped). Right, and fixed truly:
  `True == 1`, and a trace writes them apart. One sentence overreaches: owed
  item 5 says this `≈` "is the kernel's". The kernel's equality is identity.
  `==` is coarser, and the two laws hold for it only because everything that
  reads an output reads it through `==` and hashing: `Par`'s wrapping, the run's
  bookkeeping, `Changes`. A parent written by hand that tells `True` from `1`
  breaks the law through it. Least change: "the kernel's, with `==` taken for
  equality of outputs; a parent must not tell apart what `==` holds equal".
- **Item 3** (`b` is given `m`). Right, and fixed truly.
- **Item 4** (a program may cause `Hold`). Right. The fix is by construction:
  `Host.perform` hands a program's cause to the program's performer only, so the
  world's modules never see it.
