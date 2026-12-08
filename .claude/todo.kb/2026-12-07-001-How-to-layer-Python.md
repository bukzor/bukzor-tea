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

Blind until this session's cut of the frozen tree is written (the
coordinator, 2026-12-08): `python-rationalize` cuts `python/tea` into
packages by hand, reading `layering/policy.md` as its spec. Don't read
`python/` past the frozen commit (the coordinator sends it once that
session's unit 067 lands), nor `python/.claude/rationalize.md`, nor its units
after 067. The coordinator compares the two cuts. When the probe runs is the
owner's and this session's to decide.

Meanwhile here, this session's recommendations, unruled: the pump's cut along
purity can go ahead, since any layering keeps that boundary; the ruling on
`Par` waits, since where its rule lives is a question of layers.

[scorer]: 2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
