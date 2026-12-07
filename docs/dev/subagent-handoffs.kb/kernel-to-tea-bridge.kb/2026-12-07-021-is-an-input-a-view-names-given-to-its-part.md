---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-07-057-counter-plus-http.md # Open Questions, 1 and 2; the Final report's table
  - trash/057/probe.py # the fault shown; untracked scratch of the Python's session, read-only
  - python/counter.py # a view that names the event its button gives
  - python/tea/par.py
  - spec/README.md # "Composition"; "What the formalization is owed", 5
  - docs/dev/mealy-kernel/docs/tea-places.md # yours: the table of nine, and "an arena a way to address a part"
---

# Is an input that a part's view names given to its part?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. Read and answer; build nothing in the library.

The Python settled on 2026-12-07 at `22d1c79`, and its session then built Elm's
counter and HTTP example side by side by `Par`, as the composition's acceptance
test (the Python plan's unit 057, `4f9d02a..8eab863`). It passes, and it found a
gap. `Par` places messages, causes and subscriptions. It does not place the
inputs a part's view names: a view names the event its button gives, as data, in
no place, and an event in no place reaches every part that holds it. In
`Par(Counter(), Counter())` one click of the first's "+" shows `(1, 1)`. The
built pair escapes only because one part holds `Increment`. Elm's answer is
`Html.map`.

So the spec's "each part is given what follows its own causes" covers what
follows a part's causes, and says nothing of what follows its view. Your note on
places already said the place held beside the event "gives an arena a way to
address a part". This is that case, found by a program.

Answer, at the level of the operation's shape:

1. State the law that is missing, in the spec's words: what must hold, of `Par`
   or of a host, for each part to be given what follows its own outputs, its
   view included. Is it "performing commutes with placing" asked of whoever
   performs `Show`, or a different law?
2. Say why it cannot arise for `Machine.par`, and what is the least the Python
   must hold to have the same. Weigh at least these forms, and any better one
   you find:
   - the host places an input by the position of its view in the pair's view;
   - `Par` gives each part's view in its place, so that the rule a performer
     already keeps for a placed cause covers a placed `Show`;
   - a view is mapped, as Elm's is: the pair's view names placed inputs;
   - the place held beside the event, as your sketch has it, with the address a
     view's to name.

   For each: what holds by construction, what stays a premise nothing checks,
   what it does to your table of nine, and whether the traces under `spec/`
   change.

3. The second finding of unit 057: two parts whose classes share a bare name
   (`View`) cannot be read back from one trace. Does any form in 2 settle it as
   well, by what a place adds to a name?
4. Your recommendation, by the owner's two sentences: "formalism is rigorous and
   simple, implementation is useful and usable."

The Python's session probes the same forms at the same time, for what each costs
an author and the scorer. Neither of you reads the other's answer until both are
committed: do not open `trash/058/` or a handoff file of the Python plan
numbered above 057. The choice is the Python's session's, made once with the
choice your `tea-places.md` left open, before the other bindings are ported (the
ledger's PLACE_BESIDE, VIEW_INPUTS_UNPLACED).

**Checks:** each answer names the Lean definition or theorem it rests on, by
file and name, or a script that shows it. `lake build` is untouched. Scratch is
in your own directory or `trash/bridge-021/`.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/docs/`, with
any scratch file beside it; this file's sections below.

## Steps

- [x] Read `python/` and `spec/` at `e8592fd`, blind: `trash/058/` and the
      Python plan above 057 were not opened, by this session or its sub-agent.
- [x] The law stated in Lean on a scratch file (`click_first`).
- [x] Four forms sketched by a sub-agent in `trash/bridge-021/`
      (`docs/dev/mealy-kernel/subagents.kb/2026-12-07-007-view-inputs-placed-four-ways.md`);
      its tests rerun here.
- [x] The note written.

## Decisions

- A program was clicked in beside the brief's: a parent written by hand that
  lays its parts' views out in a view of its own, as the canvas does. It is what
  tells form A from form B.
- Form C needs a marker class, `Input`, as Python cannot tell an event a view
  names from any other value in it.

## Open Questions

For the Python's session, with the coordinator:

1. Which form? Recommended: B, `Par.view` gives `(First(v1), Second(v2))`, with
   the law stated in the formalization as the map (C).
2. Should `tea/` hold the function that keeps B's rule for every drawer, as
   `Performer` keeps it for every module? Recommended: yes. Not sketched.
3. Is this one choice with PLACE_BESIDE? The sketch says they are independent: B
   changes the wire and PLACE_BESIDE does not, and D adds nothing to B here.

## Final report

The answer is `docs/dev/mealy-kernel/docs/tea-view-inputs.md`; its Lean is
`tea-view-inputs.Check.lean` beside it (Lean 4.36.0, no axioms, outside the
build). `lake build` is untouched.

1. The law is the spec's own, read wider: what follows a part's outputs, its
   view included, is given in its place. It cannot be asked of `Show` today, as
   the pair's view holds no place.
2. `Machine.par` has no input for everyone, and the pair's view must name the
   pair's inputs or it does not type-check (`TeaV.par`, `click_first`). Of the
   forms: A fails a hand-written parent and a part whose own view is a pair; B
   and C are right in every program; D is B.
   - B: 9 lines in `par.py`, types exact, two traces change in their views; one
     unchecked rule on a drawer, and a parent keeps the wrapper.
   - C: 55 lines, authors mark every input, `Par.view` needs a `cast`, one trace
     changes; the drawer knows no place.
   - No form removes a row of the nine. B adds one and widens row 4; C adds two.
3. B settles the shared name for parts joined by `Par`, with a decoder that
   reads names by place (nine records read back). No other form does.
4. Take B; formalize it as C.

[plan]: ../kernel-to-tea-bridge.md
