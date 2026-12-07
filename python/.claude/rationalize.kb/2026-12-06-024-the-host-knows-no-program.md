---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - python/.claude/rationalize.kb/2026-12-06-028-fourth-reviews-findings.md # it moves the test host out of a test, and restates the relation
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings: the generic host; "the program is the reader"; simpler, not smaller
  - python/.claude/rationalize.kb/2026-12-06-028-fourth-reviews-findings.md # where the test host went; the relation and "dense" as now stated
  - python/.claude/rationalize.kb/2026-12-06-027-fourth-review.md # findings 3 and 4
  - python/.claude/postbox/from/tea-trajectory-review/022-costs-of-the-latest-of-a-dense-stream.md # points 2 and 3
  - python/tea/pump.py
  - python/tea/host.py
  - python/tea/browser.py
  - python/tea/reference.py
  - python/tea/sampling.py
  - spec/README.md # "The pump", "The host", "The reference"
  - python/ask.py
  - python/canvas.py
---

# The host knows no program

**Parent:** [the plan](../rationalize.md) (twenty-fourth; briefed last)

## Problem Statement

The owner's sub-goal, 2026-12-06: "make the host entirely generic.
Eventually, before we're '1.0', the host should need no program-specific
code, or at most modular, reusable code. With the number of 'kinds' of module
minimized (ideally, zero)."

And on how to get there, of an earlier draft of this brief that named "the
one kind": "this phrase makes me nervous. I'd rather that you/they determine
the natural number of module-kinds from first principles, then work to
minimize them. The *ideal* number is zero, although i can't imagine how that
could happen."

So the number is a finding, not a target. Do not start from an answer.

**Where the host stands.** The Python's one host is the test host. A pump
asks its host for three unlike things (`interpret`, `reconcile_sources`,
`reconcile_view`) and the host pushes with a fourth (`append`, `drain`). The
test host is handed one function per program, `perform`, that knows every
cause that program has. And it does by hand what any host must: gives
`Started`; runs a source only while the program holds it; gives the clock's
reading just before each event; answers `Read(Time)` by appending an event
the pump at once takes back.

**Step 1: the natural kinds, from first principles.** Before any design,
write down what a host is obliged to do, deriving each duty from what a tea
machine is (it is given events; it causes; it holds subscriptions; it shows a
view) and from what the reference and its relation require (a dense source;
`Started`), not from the code that happens to exist. For each duty: what the
host is handed, what it gives back, when, and what state it must keep. Then
sort the duties by those properties. Each group whose properties differ is a
natural kind of module. Record the list and the count under Decisions before
going on, with the property that separates each kind from its neighbours.

**Step 2: minimize.** For each pair of kinds, ask what makes them two, and
whether that difference is real or an accident of how the pump or the program
is stated. A fold is real when the folded kind reads as one sentence a
module's author can follow, and no module carries a part it does not use.
Changing the pump, the loop or `host.py` to remove a difference is in scope;
changing what a program's author writes is not. For each kind that survives,
say why it could not fold. Then say what zero would mean (no modules: the
host is one fixed thing, or is itself a tea machine, or something else you
find) and why it is or is not reachable. An honest "three, and here is why
not two" is a better result than a forced one.

Hypotheses to test in step 2, none of them a ruling:

- The coordinator's: a host is the program's mirror image (it takes what was
  caused, what is held and what is shown, and gives events), so performing a
  cause, running a source and drawing a view might be one kind, handed
  things by class.
- A peer's (the postbox note's point 3): what a host runs for a kind of
  subscription (a reading at an event's turn for `Sampled`; a timer for a
  debounce) might be something a module supplies, so that the pump's `serve`
  names no kind, as the reference already does not.
- The review's finding 3: a dense source that offers its reading when asked
  needs no `Read` caused, answered at once and taken back off the queue. If
  `Read` goes, a program can no longer cause it, and that premise of the
  relation goes too.

**Also settle, and record under Decisions:**

1. What "dense" obliges, done once: a reading just before each other event's
   turn, the same throughout a drain. Today it is the test host's own code
   and the relation's premise; in a generic host it is written once.
2. `Started`: given once by the host, not by each host's author.
3. What the pump still asks of its host.
4. Whether the relation between pump and reference is stated any more simply
   over a host made this way.

**Deliverables.** The generic host, in `tea/`, used by every test and by
`traces.py`; each test's host is that host with test modules, and no test
hands it a function that knows a program. The doubler as a module of whatever kind it turns out to be. `spec/`'s
"The pump" and "The host" restated, and its traces regenerated if they
change. `ask.py` and `canvas.py` unchanged: a program does not know its host.

Do not build a real arena (a terminal, a browser). But the claim "generic" is
only as good as the second host that could be assembled: under Open
Questions, say in a few lines what a terminal host for `ask.py` would be made
of, and whether any of it would be program-specific.

**How to work.** Steps 1 and 2 on paper first, in this file. Then try the
shapes that survive in `trash/024/`, at least two, each carried far enough to
run the asker's and the canvas's scripted runs. Choose by how a module reads
and how little the pump knows. If two shapes are close, or the count you
reach is one you cannot defend against the next lower, stop there and report
with the costs of each; do not land a coin-flip. Otherwise build the winner
in commits that each pass the checks, the record last.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/024/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
