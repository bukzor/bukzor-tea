---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md
  - python/.claude/rationalize.kb/2026-12-06-027-fourth-review.md # the findings, by number
  - trash/027/premises.py # and premises.out: the probes behind findings 1 to 3
  - python/ # every .py file
  - spec/ # all of it
---

# The fourth review's findings

**Parent:** [the plan](../rationalize.md) (twenty-eighth)

## Problem Statement

The fourth review found the design sound and eleven things wrong. Fix them as
ruled here, by the review's numbers. The spec and the Python change together
wherever a statement is in both.

**Commit 1, the relation (finding 1, with 2 and 3).** It is the one theorem
handed to the formalizer, so its premises must be true, needed and tested.

- Add the missing premise: no `Sampled` is taken at a dense source, or at a
  class above one. First ask whether it can be made unwritable or refused
  when the subscription is made, simply; if so, that beats a premise.
- Premise 3 ("no `Each` of a dense source"): the review could not make it
  fail in five tries, and unit 022 said it was needed. Find the case that
  needs it or drop it; if you drop it, say in the docstring's place for such
  things, and in the spec's "owed" section, that its needlessness is
  observed, not proven.
- A test for each premise's need: with the premise broken, the two runs
  differ. The review's probes are the cases.
- Finding 2: "`Started`, given once, first" is false as stated. Say what is
  true (first among the events that are not readings of a dense source),
  wherever it is said.
- Finding 3: a program can cause `Read` and be given the reading. For now,
  state it where the premises are stated: a program does not cause `Read`.
  Whether `Read` should exist at all (a host that offers a reading as a
  function, not as a cause answered at once) belongs to the host's unit, 024;
  note under Open Questions what you see, and do not build it.

**Amended 2026-12-06 20:35, while you run, for commit 1.** A peer session,
`tea-trajectory-review`, has two points on how the relation is stated
(`../postbox/from/tea-trajectory-review/022-costs-of-the-latest-of-a-dense-stream.md`,
a peer's claim; the owner called it worthwhile and ruled nothing; read it).
The coordinator takes both as the wording to aim for, if the code bears them
out:

- The premise "the host gives a reading just before each other event" is not
  a law on hosts so much as what "dense" means: a dense source is one that
  has an event just before any other event's turn. State it once, as that
  definition, where `Time` and dense sources are defined and in the spec, and
  let the relation's premises refer to it. Check it against the review's
  finding 1 (the missing premise, a `Sampled` taken at a dense source) and
  finding 2 (`Started` is not first): both may follow from the definition, or
  not; say which.
- The relation stated once for every kind: a host may leave out any event of
  a dense source whose leaving-out changes nothing the subscription's machine
  gives. For `Sampled` that is every reading but the one just before each
  `at` event. If the relation's docstring can say that sentence and the
  premises you tested are its instances, use it; if a premise does not fit
  it, that is a finding for Open Questions.

**Commit 2, unlike things apart (findings 4, 5).**

- Finding 5: split `monitor.py` as the review says, the trace tool's code to
  `tea/trace.py`, its test beside it. `sampling.py` stays as it is.
- Finding 4: the test host and the fixtures that several tests share move to
  a module named for what they are, so that no non-test imports a test and no
  test imports a sibling test for its fixtures. A move, not the generic host:
  that is 024's.

**Commit 3, words (findings 6, 7, 8, 9).** Each as the review says. For 7,
renumber the spec's pump rules into the order the pump runs them. For 8, the
spec states the order of calls a conforming trace records. For 9, each name;
`Output`'s parameters take `Machine`'s order.

**Commit 4, tests and settings (findings 10, 11).** Delete the two twin tests
the review names, after a mutant shows `traces_test.py` catches what they
caught (if it does not, keep them and say so). One run loop. One Python
version across `pyproject.toml`, the interpreter's.

Each commit passes the checks on its own; regenerate `spec/`'s traces in the
commit that changes them. The record last.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

- [x] Read the brief, the review, the peer's note, `python/`, `spec/`.
      Checks clean at the start (38 passed).
- [x] Commit 1: the relation. Probes in `trash/028/probes.py`.
- [x] Commit 2: `trace.py` out of `monitor.py`; the test host and shared
      fixtures to a module of their own.
- [x] Commit 3: words (findings 6 to 9).
- [x] Commit 4: twin tests (mutant first), one run loop, one Python version.
- [x] The record, `status: done`.

## Decisions

- Finding 1: neither a premise nor a refusal. The pump read at a reading of a
  `Sampled`'s own source, where its machine (checking the reading first)
  gives nothing; the pump now does as the machine. `at=object` stays
  writable: the time at every event but a reading. It follows from "dense":
  no reading is just before a reading.
- Premise 3 is needed, narrowed: a `Sampled` taken up at a reading of its
  source (via `Each`) starts its machine after that reading, and the pump
  reads it at the next `at` event. The broad form's other cases are observed
  only (the review's five probes), as the docstring and the spec now say.
- Finding 3 is not a premise: a program causing `Read` gave equal runs in
  three probes (the reading is one more event). Deviating from the brief,
  the spec now says what is true, that a program may cause it.
- The peer's two points: "dense" is defined once, on `Time`; the relation's
  first premise is the peer's leave-out sentence, of which the old "a
  reading just before each event" is the instance. The old "reads the same
  throughout a drain" became `Read`'s definition (the reading just before
  the turn), which the test host meets because its clock moves only between
  drains. Finding 2 follows from the definition: a reading is just before
  `Started` too.
- The premise tests need test hosts of other kinds, so `Host` is no longer
  `@final`, and `HostClass`, a generic callable protocol, types a class of
  host for both runs.
- Finding 4: two modules, not one: `tea/testing.py` (the test host, running
  a script on it both ways, `records`, and a subscription's `gives`) and
  `tea/fixtures.py` (shared events and machines). `UntilPoked`, used only by
  `pump_test`, moved there. `traces.py` imported the two programs' tests for
  their scripts, host modules and vocabularies; those moved into
  `traces.py`, which the tests now import. The mealy `given` became `gives`
  here, as it now shares a module with the other `given` (finding 9).
- Finding 9's `held` (a message, in `loop.py`) became `matched`; the pump's
  `held` (subscriptions) kept its name.
- Finding 10: eight mutants (`trash/028/mutants/run.sh`) of the trace
  writer, reader, monitor, wire and the asker; every one the twins caught,
  `traces_test.py` caught. So both twins are gone. `run` takes a `perform`,
  and is the one run loop (`ask_test`, `traces.py` and the harness).
- Finding 11: 3.14 throughout; 3.14's deferred annotations made three quoted
  return types needless (ruff UP037), so they lost their quotes.

## Open Questions

- Premise 3 does not fit the peer's leave-out sentence: nothing is left
  out; the pump's sample uses a reading from before the subscription was
  held. Arguably the pump is right and the reference's start is too late.
- For 024 (finding 3): `Read` is a function call in disguise. The pump
  causes it, the host appends the answer, the pump pops it back: a host that
  offered `read(source) -> reading` would remove `Read`, the queue
  round-trip, its assertion, and a program's reach to it.

## Final report

Four commits, each passing the checks (pyright 0, ruff clean, pytest: 38
passed before, 42 after commit 1, 40 after commit 4). Deviations: finding 1
fixed in the pump, not by a premise or a refusal; finding 3 not made a
premise (not needed), the spec saying instead that a program may cause
`Read`; finding 4 as two modules, and `traces.py` given the scripts it took
from tests; the mealy `given` renamed early. The wire did not change; the
traces regenerated identical in every commit. For the formalizer, the
relation now has three premises, each with a test that the runs differ
without it.
