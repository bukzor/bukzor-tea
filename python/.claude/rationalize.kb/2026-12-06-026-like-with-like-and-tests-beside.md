---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings: tea.py as the public interface; "the program is the reader"
  - python/.claude/rationalize.kb/2026-12-06-022-every-subscription-is-a-small-machine.md # what sampling.py became
  - python/tea/ # all of it
  - python/*.py
  - python/README.md
---

# Like with like, and each test beside what it tests

**Parent:** [the plan](../rationalize.md) (twenty-sixth)

## Problem Statement

The owner, 2026-12-06, relayed verbatim by the session `bukzor-tea-git-63`,
which reviewed `tea.monitor` and `tea.sampling` for them. Their aim: "My aim
is to get things to minimal."

1. "let's separate groups of code with differernt properties: the two halves
   of sampling.py are unlike each other."
2. "remove items from te4a.py that are only "exerntally" used by tests -- any
   such tests should "move in" as sibling files, x.py tested by x_test.py"

The relaying session's reading, a peer's claim: verify it against the tree as
unit 022 left it, which rewrote `sampling.py`.

- The two halves: what the run path uses (the subscription, its event, what
  the pump and a program import), and the reference (reached only from
  tests). After 022 the halves may have moved; the instruction is the
  principle, code with different properties apart, so apply it wherever it
  holds, and name each module for what its contents have in common.
- Names in `tea.py` with no user outside `*_test.py`, at unit 021: `Read`,
  `UNSTARTED`, `step`, `held`, `Divergence`, `Record`, `monitoring`,
  `replay`, `Pump`, `Sampling`, `vocabulary`.

Since the relay, unit 022 landed. The reference is its own module,
`tea/reference.py`, and `sampling.py` holds `Sample`, `Sampled` and its mealy
machine, `Latest`. So the split the owner asked for has partly happened; check
what remains. One thing does: a subscription now carries two things with
different properties, `match` (what the pump and `step` use) and `step` with
its successor states (its meaning, which only the reference runs), and 022
left open that nothing checks the two agree. Say whether they come apart
cleanly, and if not, what would have to change; a test that they agree, for
`Each` and `Sampled`, is in scope.

The coordinator's reading of (2), [!DRAFT] 2026-12-06, vetoable: take it
literally. `tea.py` then holds what a program is written with, and nothing
else: the same line `tea.py`'s docstring already draws for a browser host
("not here: `from tea import browser`"). A host, a test, or a tool reaches the
pump, the loop, monitoring's reading side and the reference by their own
modules. This does not undo the owner's ruling for `tea.py`; it says whose
interface it is. If a name a program does not use still reads as part of what
a program author must know (judge by `ask.py`, `canvas.py` and the README),
keep it and say why.

The owner, on a host reaching the pump by its own module: "a tea_host.py
containing what host needs, separately, might be a good idea. maybe. but if
it's just pump, probably not". So do not make one on spec. List in your Final
report what a host author needs that a program author does not (the pump;
`Read`, which every host answers; anything else you find), and what a tool
that reads traces needs. If the host's list is the pump and little more, a
host imports the pump's module and there is no second interface file. If it
is more, propose the file and its contents under Open Questions; do not
build it.

For the tests:

- A test of a module in `tea/` is its sibling, `tea/x_test.py` for
  `tea/x.py`, and imports from the module, not through `tea.py`.
- `monitor_test.py` and `pump_test.py` sit outside `tea/` and import `ask` and
  `canvas`. Sort their tests by what each one tests. A test of a program is
  `ask_test.py` or `canvas_test.py`, beside it. A test of the library that
  needs some program should not make `tea/` depend on the examples above it:
  give it a small program of its own, or say why the example is the right
  subject.
- No test is lost: the same behaviours are tested after as before, and you
  say how you checked (a mutation or two seen red is enough).

Moves and renames, not redesign: no behaviour changes. Commits that each pass
the checks; a move in its own commit, apart from any edit, so the diff reads.
The record last, listing what left `tea.py`, what stayed and why, and where
each test went.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
`python/pyproject.toml`, this file.

## Steps

## Decisions

## Open Questions

## Final report
