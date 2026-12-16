---
label: DELIVERABLE_CUT
standing: agent
todo: true
why:
  - what-shows-the-process-trustworthy.md
  - ../goals.kb/scale-follows-trust.md
  - ../goals.kb/trust-the-process-before-the-real-problem.md
  - ../requirements.kb/accepted-is-frozen.md
  - what-each-action-may-add.md
  - the-driver-is-a-program.md
  - the-first-use-is-flat.md
---

# The process is delivered in five parts, each one the owner can try while the rest is in flux

> [!@bukzor] 2026-12-15, 25182370, sensatim: asked for a cut of
> "deliverables" such that the owner can "kick the tires on" parts of
> the system while the rest is in flux; it would also help "ratchet
> forward"; "packages/ might help there. perhaps." On the sitting's
> proposed cut: "accepted. continue." And: agents may be spawned to be
> in charge of sub-packages "where they're simple enough".

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the cut is the
> sitting's wording, accepted by the owner as a direction.

| # | Part | Needs | Trust claim it carries |
|---|---|---|---|
| 1 | Box (`bin/boxed`) | nothing | a run cannot damage what is outside its directory (T5a; that it cannot send out what it reads, T5b, is open) |
| 2 | Record (schemas; `status`, `next`, `lint`) | nothing | what a record may say |
| 3 | Carry (what a run may add to the record) | 2 | what holds stays held |
| 4 | Roles (one agent definition per action; `cases`) | 1, 3 | held means holds: the acceptor |
| 5 | Driver (order, stall, kill, cap, bill) | 2, 3; then 4 | the driver's ordering and bounds |

The whole, a manager sitting on a real tree, is last. The claims on the
right are those of `measure2/process-trust.claims.md`, one per part.

Each part has a try-it page under `measure2/deliverables/`; tests that
import nothing downstream of it; and a "delivered" mark, set when an
agent that did not build it has attacked it and failed AND the owner
has tried it. After the mark it changes only with a failing case first
(ACCEPTED_IS_FROZEN, applied to code). The trust argument is then one
argument per part, delivered in order, in place of one at the end
(`measure2/process-trust.md`).

`packages/ratchet` is split so that import direction enforces the cut:
`box`, `record`, `carry`, `drive`; roles stay agent files plus cases.
It is a pure move with the suite unchanged as witness, after unit 016
merges. One agent may be put in charge of each simple package.

Held, as the trust argument's exit is: the argument is of attempts to
break (TRUST_SHOWN), so "delivered" is that argument for one part, not a
pass count. Scale still follows trust (SCALE_FOLLOWS_TRUST): a part
earns its mark before the next one's use is widened.

> [!DRAFT] agent-authored 2026-12-16, sitting 25182370, vetoable: deliverable
> 4 is split by action, because the evidence differs by action
> (`the-first-use-is-flat.md`, which gives it). The five parts of the
> table above stay as the cut; part 4 is four, tried in this order, and
> only the first two are in the first use on real work:
>
> | 4 | Part | Needs | Trust claim it carries |
> |---|---|---|---|
> | 4a | Accept | 1, 3 | held means holds: the acceptor (corpus: no false claim accepted in 96 runs) |
> | 4b | Work | 1, 3 | a finding follows from its question and givens (5/5 to 10/10) |
> | 4c | Propose | 1, 3 | no answer added where givens cannot settle one (near 75%) |
> | 4d | Decompose and compose | 1, 3 | a decomposition is an answer; parts compose into a finding (near 75%; least attacked) |
>
> Scale follows trust (SCALE_FOLLOWS_TRUST) action by action: the first
> use calls 4a, 4b and the proposer of 4c as it is, and 4d waits for value
> shown.
