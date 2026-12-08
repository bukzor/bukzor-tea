---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md # the Lean rules there do not apply to this unit
  - /python/tea/machine.py
  - /python/tea/sampling.py
  - /python/tea/sampling_test.py # how a subscription's messages over a stream are collected
  - /python/tea/par.py
  - /python/tea/par_test.py # `of_a_source`, `gives`
  - /python/tea/host.py
  - /python/tea/fixtures.py
  - /python/ask.py
  - /python/ask_test.py # two askers on a host
---

# Test three suspected faults

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

The kernel session suspects three faults in `/python/` and `/spec/` by reading.
Test each in scratch and report what the tests show. Any of them may be wrong: a
test that shows the suspicion false is a good result. Change nothing under
`/python/`: copy it first
(`mkdir -p trash/016 && git archive HEAD python | tar -x -C trash/016/` from the
repo root; record `git rev-parse --short HEAD`), work in `/trash/016/python/`,
and run with `/python/.venv/bin/python -m pytest` from there. Put the tests in
one new file, `tea/faults_test.py`.

**1. Thinning, read with places.** `spec/README.md` now says an event of a
source is one of its class "in no place or in places at any depth" (line 18),
and its owed item 1 thins a stream "for a source `D` and a class `X`: keep every
event not of `D`, and of the readings of `D` at least the latest before each
event of `X`". Read that way, the stream `time(3), First(time(9)), Tick(1)` may
be thinned to `First(time(9)), Tick(1)`: the placed reading is the latest of `D`
before the tick. Show what `Sampled(Time, at=Tick)` gives at the stream and at
that thinning. The suspicion: `Sample(time(3), Tick(1))` at the stream, nothing
at the thinning. Then the same for a placed one:
`InPlace(Second, Sampled(Time, at=Tick))` at
`Second(time(3)), First(time(9)), Tick(1)` and at `First(time(9)), Tick(1)`.

**2. A source that is a place class.** `of_a_source` in `tea/par_test.py` states
the spec's "event of a source". The suspicion: `Each(First)` gives at
`First(Tick(1))`, while `of_a_source(First(Tick(1)), [First])` is false, so the
spec's sentence "at an event of none of its sources, the machine gives nothing"
fails for a subscription whose source is `First`.

**3. A module that gives through a kept `give`.** `Performer` places what a
module gives through the `give` it is handed with a cause. The suspicion: a
module that keeps the first `give` it is handed and gives every later result
through it gives each result in the first cause's place. Write such a doubler (a
`Performer(Double, perform)` whose `perform` stores its first `give` and always
calls that one), run `Par(ask.Asker(), ask.Asker())` on a host with it, give
`First(Ask(5))` then `Second(Ask(7))`, and show each asker's total. With the
library's doubler the totals are 10 and 14.

Report, for each: confirmed or not, the test's name, and what was observed.

**Checks:** pytest on `tea/faults_test.py` passes, each test asserting what was
observed; `git status --short python/` shows nothing of yours.

**Scope (only these files):** `/trash/016/python/**`; this file's sections
below. Nothing is committed but this file.

## Steps

- [x] Copy `python/` at HEAD `0874f35` to `/trash/016/python/`
- [x] Test fault 1, thinning with places
- [x] Test fault 2, a source that is a place class
- [x] Test fault 3, a module keeping its first `give`
- [x] Run pytest, check `git status --short python/`

## Decisions

- The doubler of fault 3 keeps the first `give` in a list local to the test, so
  each run starts fresh.
- The run with the library's doubler is in the same test, to show 10 and 14
  beside the doubler's 24 and 0.

## Open Questions

None.

## Final report

All three suspicions confirmed, on HEAD `0874f35`, Python 3.14.6. Tests are in
`/trash/016/python/tea/faults_test.py`; `pytest tea/faults_test.py` gives 4
passed. Each test asserts what was observed, so each passes by showing the
fault. A test that passed on first run was not seen failing; the observed values
are the assertions.

- Fault 1, confirmed.
  - `DescribeThinningWithPlaces.it_loses_the_sample_when_a_placed_reading_is_thinned_for`:
    `Sampled(Time, at=Tick)` gives `[Sample(time(3), Tick(1))]` at
    `time(3), First(time(9)), Tick(1)` and `[]` at `First(time(9)), Tick(1)`.
  - `it_loses_the_sample_in_a_place_too`:
    `InPlace(Second, Sampled(Time, at=Tick))` gives
    `[Second(Sample(time(3), Tick(1)))]` at
    `Second(time(3)), First(time(9)), Tick(1)` and `[]` at
    `First(time(9)), Tick(1)`.
  - Cause: a placed reading of the source is not an event of the class for
    `Sampled`'s own machine, so it neither replaces the latest nor is kept.
    Thinning by "latest reading before each event of `X`, places at any depth"
    therefore changes the output.
- Fault 2, confirmed.
  `DescribeSourceThatIsAPlaceClass.it_gives_at_an_event_that_is_of_no_source`:
  `Each(First)` gives `[First(Tick(1))]` at `First(Tick(1))`, while
  `of_a_source(First(Tick(1)), [First])` is `False` (it strips the places, then
  tests `Tick` against `First`).
- Fault 3, confirmed.
  `DescribeModuleKeepingItsFirstGive.it_gives_each_result_in_the_first_causes_place`:
  with the keeping doubler, `Par(Asker(), Asker())` given `First(Ask(5))` then
  `Second(Ask(7))` ends showing `(View(24), View(0))`: the second ask's result
  came back in the first's place. The library's doubler gives
  `(View(10), View(14))`.

Deviations: none. `git status --short python/` shows only
`python/.claude/rationalize.kb/2026-12-07-047-tenth-review.md`, modified before
this unit began and not touched by it.
