---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings: the generic host; "the program is the reader"; simpler, not smaller
  - python/.claude/rationalize.kb/2026-12-06-028-fourth-reviews-findings.md # where the test host went; the relation and "dense" as now stated
  - python/.claude/rationalize.kb/2026-12-06-027-fourth-review.md # findings 3 and 4
  - python/.claude/postbox/from/tea-trajectory-review/022-costs-of-the-latest-of-a-dense-stream.md # points 2 and 3
  - python/tea/pump.py
  - python/tea/testing.py # the test host, since 028
  - python/tea/fixtures.py
  - python/traces.py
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

**Amended 2026-12-06 21:15, while you run.** A peer session,
`lean-vs-python`, read the Lean beside the Python and left
`../postbox/from/lean-vs-python/024-the-relation-and-what-a-monitor-writes.md`.
Read its sections 1 and 2; the coordinator ran both probes and they show what
it says. (Its section 3, a ruling on monitors, is unit 029's, after you: do
not act on it.)

- Section 1: the relation fails with no stated premise broken. One event
  gives the program two messages; the first causes something, the second
  takes up the subscription that holds its result. The pump performs between
  the two messages and the host drops the result; the reference performs
  after both. "Their hosts giving the same events" hid it. Two repairs are
  offered: the host does not gate what it gives (the pump already drops what
  is not held at its turn), or the pump performs what an event's messages
  caused once all of them are stepped. This is squarely yours: which of
  gating and performing is a host's duty and which the pump's falls out of
  step 1. Whichever you choose, the probe becomes a test, and the relation is
  stated so that it does not lean on "the same events" where what a host
  gives depends on the run.
- Section 2: the third premise goes if the latest reading of a dense source
  is kept in one place, not by each `Sampled`. That bears on the hypothesis
  that a dense source offers its reading when asked. If your design makes
  the premise unnecessary, remove it with a test; if not, leave it and say
  what would.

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

- [x] Read the brief, its amendment, the reading, the peer's probes (both
      reproduce). Checks clean at the start (40 passed).
- [x] Step 1, the kinds, on paper (Decisions).
- [x] Step 2, minimized, on paper (Decisions).
- [~] Shapes in `trash/024/`.

## Decisions

- **Step 1.** A host's duties, from what a machine is and what the reference
  needs (handed / gives back / when / keeps):
  run a source: whether its class is held / events, unprompted / when that
  changes, and whenever the world gives / a listener. Perform a cause: the
  cause / events, now or later / once, after its turn / its own. Draw: the
  view / nothing / when it changes / the surface. Read a dense source:
  nothing / a reading, at once / at a turn / the present value. Start, queue,
  drain, judge what is held: generic, no module. Judging is at the turn
  (`step`), so gating at arrival is no host's duty: it loses what the
  program holds at its turn (the peer's section 1). A source runs while
  held only to spare the world, never to filter. Natural kinds, by the
  property that separates them: performer (handed an edge, each once),
  source and drawer (handed a level, anew when it changes), dense reader
  (pulled; a value back, no `give`). Four.
- **Step 2.** Source and drawer fold: each is handed one level-output anew
  when it changes, and brings the world to match; that one may give events
  and one not is no difference (a performer may give nothing, `Log`). A
  reconciler, handed its own level only, carries nothing it does not use.
  Performer and reconciler do not fold: performing is once per cause,
  reconciling is idempotent to a level; folding means minting `Start`,
  `Stop` or `Draw` causes. Dense reader and performer were folded, as
  `Read`, and finding 3 shows that a call in disguise. Dense reader and
  reconciler: pulled at a turn versus pushed on change. So three:
  performer, reconciler, dense reader. Zero needs a host that is one fixed
  thing, so every cause the library's and one arena: not while a program
  names its own causes (`ask.Double`). What a host runs for a kind of
  subscription (hypothesis 2) is the library's, not a host module: no
  program or arena supplies it; it stays the pump's until a third kind.

## Open Questions

## Final report
