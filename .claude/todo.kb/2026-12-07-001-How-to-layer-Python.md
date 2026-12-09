---
managed-by: Skill(llm-subtask)
status: open
---

# How to layer Python

> [!DRAFT] agent-authored 2026-12-07 by the session `gmvc-layers`. The owner,
> of the recommendations it states: "recommendations accepted, tentatively,
> without review." Vetoable throughout.

**Priority:** beside the scorer sprint ([the scorer][scorer]). What a universe
is and how access is restricted need no scorer, and a declared layering is
what that sprint's wiring term waits on. Finding a cut from the scorer's
evidence, and the second success criterion, wait for its "good enough to use".
(The coordinator, 2026-12-07, on the owner's starting both at once; vetoable.)
**Complexity:** a sprint of its own, in `/layering/`, apart from `/python/`;
then one unit to bring it back
**Context:** the owner, 2026-12-07: "i further suspect that we want 'layers'
-- type universes that have restricted access to one anothers' types, such
that reasoning per-universe is simplified, and we by construction can't form
a 'ball of hair' of types". And: "perhaps a generic 'how to layer python'
sprint? to be worked out separately then brought back to this work when it's
ready".

## Problem Statement

Forty units of review and repair have moved concerns between the parts of
`python/tea` without settling where they belong: sampling has lived in the
program, the pump, a reference machine and the host. The owner suspects the
representation holds too much in one universe of types, so that hammering
moves lumps and exposes nothing.

Layering is also what the project is for. The lower layers are the
generalized MVC and TEA is one arrangement on top of them, and today no line
in the Python says where one ends.

> [!@bukzor] 2026-12-07, verbatim, on which package is the second case: "x y
> problem. let's focus on Y, instead. nevermind agent suggestions on
> methodology, except where they're helpful. IMO it's a mistake to focus on any
> existing software. Instead let's consider, discuss the generic problem." So
> the method below, "forced by cases", is superseded: the sprint starts from
> the generic problem.
>
> [!@bukzor] 2026-12-07, sensatim, in the same discussion:
>
> - A policy's friction must buy more than it costs; the test is "what goes
>   wrong if we go with a lower-friction policy?"
> - The policy should map across languages (Rust, Lean 4, TypeScript, Python,
>   more): a spec that sits apart from any language, lowered to each.
> - The generalized MVC may be watched to keep the sprint on course, but not
>   used as motivation in its reasoning.
> - Their mental image, "a gesture at", not a proposal: each layer a package,
>   reaching another layer only through a single-purpose submodule for that
>   layer; how much such a submodule must hide of the other's types is open.
> - Use cases offered: defining the OSI layers; for contrast, XSS in web
>   scripting (html-in-js, css-in-js, html-in-css-in-js). The agent is to offer
>   better cases, from criteria found apart from any offered example.
> - The initial use is two cases, each "seven-year-old compatible": in a domain
>   children are conversant with.

## Current Situation

By reading at `1a870c7`, unmeasured:

- Every event is `object`, told apart by `isinstance`: the pump's causes,
  the host's, the world's events and a program's are one sort.
- `Machine.subscriptions` gives subscriptions that name the world's classes,
  so a part with no world (`canvas.py`'s `Clock`) names `browser.Frame`.
- `tea/tea.py`, what a program is written with, imports from `host.py`.
- Nothing checks which module may import which.

## Proposed Solution

Not designed. The sprint is generic in its method and forced by cases: a
frozen copy of `python/tea`, and one unrelated package of the owner's. A
method with no case yields rules that nothing tests.

What it brings back:

- [ ] What a universe is, in Python: a group of modules and the types it
      gives out.
- [ ] How access is restricted, in two grades. Who may name whom: a contract
      over imports, checked. Who may carry a type without inspecting it: a
      type parameter. And what a breach is: `object` with `isinstance`
      across a boundary.
- [ ] How a cut is found in a tree that exists, from the scorer's evidence,
      in place of one imposed on it.
- [ ] One check that joins the line of checks in `python/README.md`.

## Implementation Steps

- [x] The case studies chosen: school and home, and kids' finance
      (`/layering/case-studies.md`, with the cases left for future work).
- [ ] The sprint, on the two cases: what a universe is, and how access is
      restricted. The policy so far: `/layering/policy.md`.
- [ ] The scorer sprint reaches "good enough to use".
- [ ] How a cut is found, from the scorer's evidence.
- [ ] Its method applied to `python/tea` as it then stands, as a probe in
      `trash/`, for the owner's ruling.

## Open Questions

- Whether the layers are found per project or are a fixed few (a kernel of
  machines, a program's vocabulary, a run, an arena, observation).
- Whether Python's checkers can state "may carry, may not inspect" for
  anything but a type parameter.
- What it costs a program's author: `canvas.py` must read no worse.

## Success Criteria

- [ ] Applied to the frozen `python/tea`, the method gives a cut in which
      each layer's tests run without the layers above it.
- [ ] The scorer's heaviest part is lighter after the cut than before.
- [ ] It returns with a cut for `tea`; a method alone does not serve the
      generalized MVC, so the sprint is boxed in time against that.

## Notes

The probe (the owner, 2026-12-08, by the coordinator's record in
`/.claude/todo.md`): apply the policy as it is now ruled to `python/tea`, and
argue each difference from the Python's own cut by the claim that forces it.
That cut is `python-rationalize`'s unit 068, by hand, from
`layering/policy.md` as it read at `a4cca78`; its record,
`/python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md`, holds
what the policy did not answer for that tree. Nothing of `python/` is closed
to this session. When the probe runs is the owner's and this session's to
decide.

Where the sprint is (this session, for the coordinator and whoever takes it
up):

- **The evidence.** Three studies (`/layering/probe-and-cases.md`): the
  probe of `python/tea`, whose first four changes `python-rationalize` has
  made; school and home with its change event, on paper; kids' finance in
  Python, with two change events run (a move to yen, then two currencies at
  once): wrapping a passed-on type contained nothing in either. A fourth,
  `/layering/monitor.md`: a monitor is a no-op marker where a program is
  composed and a recording machine where the run is made; the strict form
  (A′) is the owner's plan of record, its timing open
  (`/layering/followups.md` has the plan that made these).
- **The benefits.** `/layering/benefits.md` says which rules bear which
  benefit, under the owner's names for them. Six are proved in Lean
  (`/layering/lean/`, `check.sh`), three of them only as reworded. A limited
  blast radius has two parts: the typed, proved; the untyped (every
  dependent, at any distance), on paper.
- **The policy.** `/layering/policy.md`, each line marked the owner's, the
  agent's, open or derived. `/layering/python-claims.md` is its lowering into
  Python, and `/layering/python-tea.md` the probe so far.
- **A check for `python/README.md`'s line, ready to use.** One pyright run
  with an execution environment per layer, listing only the layers it
  declares, reports an undeclared import with no new tool:
  `/layering/python-strict.d/configure.py`, findings in
  `/layering/python-strict.md`.
- **Parked by the owner, unowned.** The bindings of Python's standard library: a strict
  standard library, with a runtime package and a typing package, shown
  possible by probes.
- **For the scorer.** The policy puts no pressure on a layer's size or a
  graph's density and leaves that to the scorer (SIZE, the agent's). A
  layering is declared in each layer's dependency list, not in a file of its
  own.
- **Lean as a host.** No lowering into Lean is started; two probes of its
  imports are in `/layering/hosts.d/`. Open and per host: how the two
  namespaces are spelled, and whether a world namespace pays where an effect
  already shows in the type (SPELLING, WORLD_WHERE_TYPED).
- **Elsewhere.** What a layer's inside is, Python submodules, the public
  interface against OWN_TYPES, and the words "layer" and "strict layer": the
  session `layers-within-layers`, on `/layering/layers-within-layers.brief.md`.
- **Open.** How much an edge hides (HIDING); how a cut is found from the
  scorer's evidence.
- **Waiting on the owner.** Whether `/layering/lean/` follows the scorer's
  ruling for plain Python (PLAIN_PYTHON in `/measure/formalization.md`). This
  session recommends keeping the proofs that hold, writing no new Lean until
  the policy settles, and starting the nesting work in plain Python. The
  untyped blast radius's graph half, a corollary of HERMETIC, waits on that
  answer and on `layers-within-layers`.

Meanwhile here, this session's recommendations, unruled: the pump's cut along
purity can go ahead, since any layering keeps that boundary; the ruling on
`Par` waits, since where its rule lives is a question of layers.

[scorer]: 2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
