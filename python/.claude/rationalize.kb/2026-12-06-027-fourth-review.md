---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria, the owner's rulings, "For the owner"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - python/.claude/rationalize.kb/2026-12-06-017-third-review.md # the form of a review, and what the last one found
---

# A fourth review, of the Python and the spec

**Parent:** [the plan](../rationalize.md) (twenty-seventh)

## Problem Statement

Since the third review the design has changed more than in any stretch before
it (units 018 to 026): a subscription is an object and a mealy machine; the
reference is generic; the pump serves `Sampled` itself; starting is an event;
`tea.py` holds only what a program is written with; tests sit beside their
subjects; `spec/` was rewritten from the Python. Nobody has read the whole
since. You have seen none of it being made: read it cold.

Review, and change nothing but this file. Judge by the owner's standard and
rulings as `CLAUDE.md` and the plan give them:

- **The reading test**, line by line where a line fails it: quote the line,
  say what it says in English, and why that is not sense. Names, annotations,
  docstrings, module homes.
- **Simpler, not smaller.** Each piece understood alone; no piece holding a
  case for another's sake; nothing that does nothing useful. Tests count:
  1,100 of the tree's lines are tests, and some behaviours are now tested
  twice by design (026). Say whether each twin earns its place.
- **Unlike things together.** The owner asked for code of different
  properties to be separated. 026 left two known cases (`sampling.py`'s
  `match` beside its mealy machine; `monitor.py`'s `Monitor` beside `replay`
  and `Divergence`). Judge both, and find any others.
- **The spec against the Python.** Every statement in `spec/` checked against
  the file it names. A statement the Python does not bear out is a finding;
  so is a thing the Python does that the spec is silent on and a formalizer
  would need.
- **The relation's premises** (`tea/reference.py`'s docstring): are they
  true, are they all needed, and does the test exercise each?
- **The acceptance criteria:** does each still say something the code does,
  and is there code no criterion needs?

Probes go in the repository's `trash/027/`. A finding you could not make fail
is marked as such.

Report as findings, most serious first, each with the file and line, at most
100 lines in all, then: a verdict in one sentence; the findings you would not
act on, and why; and what you would hand a formalizer as it stands.

**Scope (only these files):** this file; `trash/027/**` (untracked).

## Steps

- [x] Read cold: every `.py` under `python/`, all of `spec/`. Checks clean
      (pyright 0, ruff, format, pytest 38 passed).
- [x] Probes in `trash/027/`: `premises.py` (output `premises.out`; run from
      `python/` with `PYTHONPATH=.`), and `tree/` (a copy of `python/`).
- [x] Findings, verdict, what not to act on, what a formalizer gets.

## Decisions

- I followed the brief's limit (findings in at most 100 lines; they come to
  about 80) rather than `CLAUDE.md`'s 60, because the brief is the more
  specific. The whole record comes to about 125 lines.

## Open Questions

- Finding 1's remedy: drop premise 3, or say what it guards that no probe found.

## Final report

1. **The relation's premises are wrong by one in each direction**
   (`tea/reference.py:35-41`, `spec/README.md:165-172`). Missing: no
   `Sampled` is taken at a dense source or a class above one. Probed:
   `Sampled(Time, at=Time)` gives the program eight samples as written and
   none by its reference; `at=object` gives sixteen against eight. Premise 3
   ("no `Each` of a dense source") I could not make fail: five programs hold
   `Each(Time)` beside, before or after a `Sampled`, held always or toggled
   within an event, and each is given the same as by its reference.
   Premises 1 and 2 are needed: a host with no reading before each event, and
   a clock that moves at each `Read`, each make the two runs differ. The test
   (`pump_test.py:326-373`, `canvas_test.py:68-89`) exercises none of them.
   Its host satisfies 1 and 2 by construction, and no test program comes near
   3 or the missing premise. The probes are the only evidence of need.
2. **"`Started`, given once, first" is false** (`spec/README.md:16`,
   `tea/host.py:17`, `tea/pump.py:27-28`, `pump_test.py:26`). The test host
   gives `Time(0)` before it. Probed: a program holding `Each(Time)` and
   `Each(Started)` is given `(Time(now=0), Started())`. It is first among the
   events a source gives, not among the dense readings.
3. **"Only a pump causes `Read`; a program never does"** (`spec/README.md:135`)
   is not enforced. Nothing stops a program's `Caused` from including `Read`:
   the pump's `interpret: Callable[[Caused | Read], None]` (`pump.py:40`)
   accepts both. Probed: a program that causes `Read(Time)` at the start is
   given the reading as an event. Make it a premise of the relation, or keep
   `Read` out of a program's reach.
4. **The test host lives in a test** (`tea/pump_test.py:22`). `Host`,
   `Give`, `Script`, `run`, `given` and `as_written_and_reference` are a tool.
   `traces.py` (not a test), `ask_test` and `canvas_test` all import it, and
   the spec calls it "the Python's one host". The same pattern holds for
   fixtures: `UntilPoked` (`reference_test.py:48`) is used only by
   `pump_test`, and `Counter` (`machine_test.py:21`) is not used in
   `machine_test`. They need a module named for what they are. That is 024's
   ground, so do it with 024.
5. **`monitor.py` holds two users' code** (the 026 case). `Monitor` and
   `monitoring` (lines 76, 88) are a program's. `replay`, `Divergence`,
   `Record.as_json`/`from_json` and the `load_json` and `method` aliases
   (15-16, 48, 126, 133) are a trace tool's. Split: `Record` stays; the rest
   goes to `tea/trace.py`, with the JSON methods as functions. Then
   `monitor.py` imports no `json`. 75%.
   `sampling.py`'s `match` beside its machine: these are *not* unlike. Both
   define one subscription, and a reader checks them against each other.
   Keep.
6. **"Message" and "event" are not the same thing for a part.**
   `machine.py:77-78` says a machine's messages are "each an event". The
   help's messages are `Action` strings. `Sample`'s docstring says it is
   "taken at an event" (`sampling.py:14`), yet the canvas builds
   `Sample(time, action)` by hand (`canvas.py:136,263`). The spec repeats it:
   "a program … meets nothing else" (`spec/README.md:11-12`) holds only of a
   whole program. Fix the docstrings: a message is what the holder is
   handed, and a `Sample` is a reading and what it was taken at.
7. **The spec's statements that read wrong.** Pump rules 3 and 4 run in
   reverse order (`spec/README.md:118-122`, `pump.py:67,72`). The spec was
   retconned, so renumber them. "Its host is handed each anew when it
   changes" (`:66-68`) is wrong for subscriptions: the host is handed only
   their sources, and only when those change (`:105` has it right).
8. **The traces encode the order of calls inside `step`, and the spec does
   not say it.** Each event is recorded as `subscriptions(state)`, then
   `update`, then `subscriptions(next)` and `view(next)`; a dropped event is
   recorded with no `update`. Replay doesn't need this, since each record
   stands alone, but another binding that writes conforming traces does.
9. **Names.** `Output[Message, Caused, View]` (`loop.py:13`) has
   `Machine`'s parameters in a different order. `given` is two different
   helpers (`machine_test.py:43`, `pump_test.py:250`). `held` is a message
   in `loop.py:19` and a list of subscriptions in `pump.py:80`. "Cause one
   reading of the dense source whose readings are `source`'s"
   (`host.py:33`) should say "of the dense source `source`". `Sampled` "A
   reading of …" (`sampling.py:22`): a subscription is not a reading.
   "It holds each source they name" (`reference.py:27`): it holds an `Each`
   of each.
10. **Twin tests.** `it_reproduces_its_trace_read_back_from_json_lines` in
   `ask_test.py:51` and `canvas_test.py:91` does not earn its place.
   `traces_test.py:17` replays the spec's traces read back from disk, and
   each of those holds all four functions. I reasoned this; no mutant shows
   it. The other twins earn their places: the asker's queue, its
   reconciling, the clock monitored inside the canvas, and the canvas's
   relation cases. Each states a claim of the spec's program pages. The run
   loop is written three times (`pump_test.py:241`, `traces.py:54`,
   `ask_test.py:38`): give `run` a `perform`.
11. `pyproject.toml`: pyright checks as Python 3.15, ruff targets 3.13, and
   the interpreter is 3.14.6. Trivial.

**Verdict:** the design holds, and the spec mostly says what the Python
does. But the relation, the one theorem handed on, has a premise missing and
one that looks superfluous, and the spec states two things that are false
(`Started` first, `Read` only the pump's).

**Not worth acting on.** Deleting `match` and pairing each message with the
subscription that gave it. That would remove premise 4 of what is owed and
`Sampled.match`'s pattern trick. But `match` is what types an `object` as a
`Message`, and the pump would need a typed equivalent anyway. It would also
change what twin subscriptions do. 45%, so leave it to the formalizer as an
obligation. `Sampled`'s `= object` defaults: removing them gives 3 pyright
errors in `pump.py:92-94` (`tree/`), so they are needed. `Canvas.help:
Help` (017's 13). The `TODO(owner)` at `machine.py:72-75` is the owner's
call. Wire: a class reads back as a string, so a state that holds a class
would not replay. No state holds one.

**Criteria.** Each still describes code that exists. Nothing names `Started`
(023): add "starting is an event" to 2. Criterion 5 should add that the
spec's traces are written by the Python and checked against it. I found no
code that no criterion needs, apart from the TODO.

**For a formalizer, as it stands:** `spec/README.md`, with finding 1's
premises corrected, 2 and 3 restated, and 8 if traces are to conform. Its
obligations: the relation; that a subscription's machine gives only what its
`match` matches; that a monitor changes nothing; and that a trace replays.
