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

# A host is made of modules of one kind

**Parent:** [the plan](../rationalize.md) (twenty-fourth; briefed last)

## Problem Statement

The owner's sub-goal, 2026-12-06: "make the host entirely generic.
Eventually, before we're '1.0', the host should need no program-specific
code, or at most modular, reusable code. With the number of 'kinds' of module
minimized (ideally, zero)."

The owner has not ruled on a design. What follows is the coordinator's, each
part [!DRAFT] and vetoable; where the code refuses it, the code wins and you
say so.

**Where the host stands.** The Python's one host is the test host. A pump
asks its host for three unlike things (`interpret`, `reconcile_sources`,
`reconcile_view`) and the host pushes with a fourth (`append`, `drain`). The
test host is handed one function per program, `perform`, that knows every
cause that program has. And it does by hand what any host must: gives
`Started`; runs a source only while the program holds it; gives the clock's
reading just before each event; answers `Read(Time)` by appending an event
the pump at once takes back.

**The fold.** A program takes events and gives what it causes, what it holds
and what it shows. A host is its mirror image: it takes what was caused, what
is held and what is shown, and gives events. So a host module may be one
kind: a thing that is handed some of those, by class, and gives events of its
own classes. A doubler is handed each `Double`. A keyboard is handed whether
`KeyDown` is held. A screen is handed the view. A clock is the dense source.
A host is then a list of modules and nothing a program's author wrote, and
which module is handed what is decided by class, as a subscription matches an
event by class.

**What a host supplies per kind of subscription** (the peer's point 3). The
pump serves `Sampled` by reading at the event's turn; a debounce would need a
timer. If "what a host runs for a kind of subscription" is itself something a
module supplies, the pump's `serve` stops naming kinds, as the reference
already does. Say whether that fold is real, and build it only if it makes
the pump simpler; a sketch of the debounce's module is the check, not a
deliverable.

**Settle, and record under Decisions:**

1. The one kind, as an interface a module's author reads. How many kinds were
   needed in the end, and why each survivor could not fold. Zero is the
   owner's ideal; say what zero would mean and why it is or is not reachable.
2. `Read` (the review's finding 3). A dense source that offers its reading
   when asked needs no cause answered at once and taken back off the queue.
   If `Read` can go, a program can no longer cause it, and that premise of
   the relation goes with it.
3. What "dense" obliges, done once. A reading just before each other event's
   turn, the same throughout a drain: today the test host's own code and the
   relation's premise. In a generic host it is the host's, written once.
4. `Started`: given once by the generic host, not by each host's author.
5. What the pump still asks of its host, and whether the three callbacks
   become one.
6. Whether the relation between pump and reference is stated any more simply
   over a host made this way.

**Deliverables.** The generic host, in `tea/`, used by every test and by
`traces.py`; each test's host is that host with test modules, and no test
hands it a function that knows a program. The doubler as a module. `spec/`'s
"The pump" and "The host" restated, and its traces regenerated if they
change. `ask.py` and `canvas.py` unchanged: a program does not know its host.

Do not build a real arena (a terminal, a browser). But the claim "generic" is
only as good as the second host that could be assembled: under Open
Questions, say in a few lines what a terminal host for `ask.py` would be made
of, and whether any of it would be program-specific.

**How to work.** The shape is unsettled, so try it in `trash/024/` first:
the candidate above and at least one rival (for instance, two kinds: what
performs and what gives), each carried far enough to run the asker's and the
canvas's scripted runs. Choose by how a module reads and how little the pump
knows. If two shapes are close, stop there and report both with their costs;
do not land a coin-flip. Otherwise build the winner in commits that each pass
the checks, the record last.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/024/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
