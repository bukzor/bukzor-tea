---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last block especially
  - python/.claude/postbox/from/python-formalized-for-tea/000-the-python-formalized.md # "Reductions": endpoint L
  - python/.claude/postbox/from/lean-vs-python/024-the-relation-and-what-a-monitor-writes.md # section 2
  - python/.claude/rationalize.kb/2026-12-06-024-the-host-knows-no-program.md # its Decisions (the three kinds) and Open Questions (folds B and C, in trash/024/)
  - python/tea/ # all of it
  - python/ask.py
  - python/canvas.py
  - spec/README.md
---

# Two endpoints, probed side by side

**Parent:** [the plan](../rationalize.md) (thirtieth)

## Problem Statement

A probe: nothing lands in `python/` or `spec/`. The owner rules from what it
shows. Three positions were argued today on what a dense source is, none
built first; this unit builds before anyone argues again.

The owner, 2026-12-06, on unit 024's result and the reductions proposed in
`python-formalized-for-tea`'s note:

- On "`Read` was a call disguised as a cause": "This smells of overfit.
  What's wrong with 'a call disguised as a cause'? The intent is to cause a
  call."
- On the host taking "a clock": "smells of treating time specially again.
  'clock' should be treated as just one of innumerable edge-sources. is it?"
  (It is not: `Host` takes `clock`, `Host.read` asserts `Time`, and the dense
  reader is a kind of module with one instance.)
- On whether an `Each` of a dense source means anything: "Yes. Why wouldn't
  it? ... all data on a computer is discretized, inherently, so there always
  exist 'a moment when' the value changes. It's just that they may be
  nanoseconds apart, much more frequent than we care to call into
  user-defined general-purpose code, is what's meant by 'dense'. It does have
  a meaning, just it may be infeasible to use."
- On the note's "six things go": "that sounds attractive."
- On deleting what units 022 and 028 built: "decision making should be done
  looking at incremental cost over incremental gain. Deleting code isn't much
  of a cost."

The coordinator's reading, [!DRAFT]: the first three point one way and the
fourth another. So build both ends.

**Endpoint L, the level beside the event** (the note's `LEVEL_BESIDE_EVENT`).
A subscription's meaning is stated over the pair (reading, event). The pump's
`serve` is the definition. The reference, the relation and its premise go.

**Endpoint E, edges only.** A dense source is an edge source whose host gives
only some of its events: for one that is sampled, the latest just before each
other event. Nothing else about it is special: no `clock` argument, no reader
kind of module, no `read`. The pump runs the mealy machine of each
subscription the program holds, as `Reference` does today, so the pump and
the reference are one thing and there is no second run to be equal to. An
`Each` of a dense source gives the program whatever the host gives of it. The
case behind today's last premise (a `Sampled` taken up at a reading of its
own source) is then just what the definition says happens; say what that is,
and whether `trash/024/c`'s repair makes it better.

For each endpoint, in `trash/030/L/` and `trash/030/E/` (each a copy of
`python/`, changed until its own tests pass, with tests rewritten or deleted
as the endpoint requires, and that list kept):

1. What goes and what stays, by name: modules, classes, tests, premises,
   statements in the spec. Lines are not the measure; pieces and special
   cases are.
2. How `ask.py` and `canvas.py` read. Neither should change.
3. Where time is still special, exactly: every place the code or a docstring
   names `Time`, a clock or "dense" outside the definition of the source
   itself.
4. What a program holding `Each(Time)` is given.
5. What the formalization would be owed: the statements, in a sentence each.
   For E, the owner's two layers ("a very formal layer and a less-formal but
   fast layer, with a (ideally, proven) equivalence relation between them")
   become the full stream and the thinned one; say what the equivalence is
   and for which subscriptions it holds. For L, say what remains of that
   ruling.
6. What a debounce (give after a quiet time) needs, in a few lines, not
   built.

**Then recount the host's kinds of module under each endpoint**, taking the
owner's point that a cause may cause a call. Unit 024 stopped at three
(performer, reconciler, dense reader) by refusing to mint causes. If the
library may mint a cause from a level-output's change ("show this view",
"these sources are held"), is a reconciler a performer? Under E, is there a
reader at all? Give the count each way and what `Pump.__init__` and
`Host.__init__` take. Build it in the probe only where it is cheap; otherwise
argue it from the code.

Also say what was wrong with `Read` as it stood before unit 024, precisely:
the coordinator's claim is that the fault was only that its answer was
needed within the turn and was popped back off the queue out of order, not
that a cause led to a call. Confirm or correct.

Report: a table of the two endpoints against items 1 to 6 and the count of
kinds; then which you would build and why, in at most ten lines; then what
you could not make work. At most 120 lines in all.

**Scope (only these files):** `trash/030/**` (untracked); this file.

## Steps

- [x] Read all; `Read` as it stood before 024, from the parent of "python 024, commit 1".
- [x] Baseline: `trash/030/base/`, a copy of `python/`; checks green (39).
- [x] `trash/030/L/`: (reading, event) items; serve is the definition (35).
- [x] `trash/030/E/`: edges only; the pump runs the machines (37).
- [x] `trash/030/Ec/`: E with 024/c's repair (37); `trash/030/E1/`: E with
      level-outputs as library-minted causes, one kind of module (37).
- [x] Items 1 to 6 for each, the kinds recounted, the report.

## Decisions

- Each copy has its own `spec/` (`traces.py`'s `SPEC` is the copy's), so a
  changed trace would show. None changed. Every copy passes all four checks.
- L moves `serve` onto each subscription (`gives(level, event)`), so the pump
  names no kind; E puts `Reference.update` into the pump, so one runs.
- Relation tests became counts of messages given (`given` now monitors
  itself). Counts are unchanged but one, in E (below).
- E1 and Ec are copies of E, so E is read alone.

## Open Questions

- E puts the clock's reading before each event in the test world's `run`, not
  in the library. A real arena's sources would do the same (a browser event
  carries `timeStamp`). Or the pump could thin any source that the held
  subscriptions name only as a `Sampled`'s source: that rule needs no mark of
  density. Unbuilt.
- E gives no reading before `Started` (`TimeAtEveryEvent`: 8 messages to 7).
  A clock source that gives its reading when `Run` starts it would restore
  that reading, and with it "before all else but readings". Unbuilt.

## Final report

| | L, the level beside the event | E, edges only |
|-|-|-|
| 1 goes | `reference.py` and its test; `Mealy`; `Each.step`, `Sampled.step`, `Latest`; `Pump.serve` (now each kind's `gives`); `not isinstance(event, source)`; `Time` from `Sampled.sources`; the relation, premise, premise test and fixture; `as_written_and_reference`, `testing.gives`. Spec: "Mealy machines", `Sampled`'s machine, "a reading before even `Started`", "The reference", obligation 1 | `reference.py` and its test; `Pump.serve`, `to_give`, `read`; `Host`'s `clock`, `reading`, `read`; `World.clock`; the relation and premise; `as_written_and_reference`. Spec: "The reference", obligation 1, the pump's two serve rules, the host's clock and "a reading before each event", "but readings" in `Started` |
| 1 stays, new | `Level` (a protocol), `Subscription.gives`; the host's clock, reading and `read`; `match` | `Mealy`, `Latest`; the pump holds `machines`; `Time` and `Instant` move to `tea/clock.py`. E1 adds `Run(sources)` and `Show(view)` |
| 1 tests | 39 to 35. Two relation tests are now counts. Gone: the premise test and two reference tests. Sampled's two machine tests are now one test of `gives`. In trace_test, `Reference` is replaced by `Tally` | 39 to 37, with the same rewrites. The premise test now says what happens: `it_starts_a_sampled_taken_up_at_a_reading_having_seen_none` |
| 2 | Unchanged, traces too; the canvas holds `(KeyDown,)`, not `(Time, KeyDown)` | Unchanged, traces and sources held too |
| 3 time named | `Level`; `Pump(level=)`; `Host(clock=)`; `Host.read`, which asserts its one reading is of the class asked; `Time`, "a dense source", in `host.py`; the test world's clock | `clock.py` (the definition), `tea.py`, an example in `Sampled`'s docstring, and the test world's `run`. Not the pump, host, loop or machine |
| 4 `Each(Time)` | Nothing, ever: no reading is an event | Each reading the host gives. Here that is one before each event of the world, but not before `Started` or a result (`trash/030/scratch/each_time.py`) |
| 5 owed | Per kind, `gives : Level x E -> List M`, memoryless. `turn` over (level, event). `gives` within `match`. No relation. The two layers become one. What remains is the host's duty: the level is the latest of the clock's readings | A subscription is a kernel `Machine E (List M)`. `turn`'s state is the program and its held machines. `gives` within `match`. Thinning: for a dense D, a run on the full stream F equals a run on thin_D(F) (the latest D just before each other event), in messages and states, whenever the held subscriptions name D only as a `Sampled`'s source. The lemma is on `Latest` |
| 6 debounce | Needs memory and a timer: `Mealy` comes back over items, the pump's machines come back, and L becomes E | A `Mealy` over its source and `Time`. It is exact on F; on T it fires late unless thinning keeps the first reading at or after the deadline that its state names |
| kinds | 3: performer, reconciler, reader. 2 with minted causes: the reader cannot fold, because its answer is needed within the turn | 2: performer, reconciler. 1 with minted causes (built, E1) |
| `__init__` | `Pump(program, perform, reconcile_sources, reconcile_view, level)`, `Host(program, performers, reconcile_sources, reconcile_view, clock)` | E: as L without `level` and `clock`. E1: `Pump(program, perform)`, `Host(program, performers)` |

**The premise case (E):** a `Sampled` that is taken up at a reading of its own
source starts empty. The next reading arrives just before the next other
event, so the tick right after the take-up gives nothing. Here the program is
never given a sample (the test). 024/c's repair (Ec): the machine starts
stepped at the event that took it up. Then the program is given a sample at
every tick, exactly what the base pump gives, and no other test changes. It
improves only programs that hold `Each(D)`, which no guarantee covers. I would
not take it now.

**Is a reconciler a performer?** Yes (E1). The pump causes `Show` and `Run`
when a level-output changes, before the program's causes, so rule 3 holds.
`Performer(Show, draw)` reads as one sentence, like `Log`'s, which gives
nothing.

**`Read` before 024: confirmed, sharpened.** A cause that leads to a call is
not the fault. `Run` and `Show` are such causes and break nothing, because no
one waits on them. `Read`'s answer was needed within the turn. So its
performer had a contract that no other performer has: append exactly one
event, of the asked class, before returning. The pump asserted that contract
and then popped the event off the tail, against first-in-first-out. A second
fault followed from the first: that reading never took a turn, so `Each(Time)`
never saw it, while the host also queued a reading before each event. A
reading came by two routes.

**I would build E1** (E, with minted causes). It fits all three of the owner's
points: time is named nowhere in the pump or the host; `Each(Time)` means
what the host gives; a cause may cause a call. One thing runs (the pump is the
reference), with no relation or premise, and one kind of module remains.
`Mealy` stays, and a debounce needs it. L also removes `Mealy`, but it keeps
the reader and the clock, empties `Each(Time)` without saying so, and turns
back into E as soon as a subscription needs memory. What E owes is one
thinning lemma, about `Latest`, which replaces a relation between two runs.

**What I could not make work:** the two items under Open Questions (where the
thinning lives in a real arena, and the reading before `Started`). The
debounce I argued only, and did not build.
