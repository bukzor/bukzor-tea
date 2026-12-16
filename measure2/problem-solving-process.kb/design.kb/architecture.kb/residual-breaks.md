---
label: RESIDUAL_BREAKS
standing: agent
why:
  - what-writes-the-tree/carry-from-a-copy.md
  - what-a-run-can-see/its-view-and-nothing-else.md
  - how-a-run-is-held-to-its-bound/killed-at-twice-capped-at-what-remains.md
  - when-a-node-stalls/two-runs-that-saw-it-as-it-is.md
  - ../goals.kb/mistakes-cost-the-owners-three-pools.md
---

# The known breaks the design leaves open, and what each costs at the first scale

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The first scale is one root question on `questions/`, under
> the spend limit in force (`measure2/process-trust.claims.md`).

Each line names the known break or attack
(`measure2/process-trust.kb/known-breaks.md`, and the two attackers'
reports beside it), the claim and severity it breaks, and why it is
left.

- **R1 and R2, the login file and the network** (the box's audited
  openings, not claims). A run can read the token and send it out by
  address. Cost: the owner's account, if a run turns hostile. That
  needs a hostile model, not a mistaken one, which the process does not
  defend against.
- **K5, the parties that are not runs** (T4, S2). Sittings, managers and
  sub-agents are counted by nobody. In the review's window they were
  about 85% of the spend, so the limit bounds about a seventh of what a
  pass costs the generic pool and Fable. It stays
  `spend-counts-every-party.md`, an open question of its own.
- **K8, a work run stating what a missing given would show** (T1, S1;
  2 of 3 boxed). This is the work role's behaviour, which no machinery
  change reaches. It rests on the acceptor catching it. Cost: a holding
  answer that asserts an unstated value, read by the owner as settled.
  The fix belongs to the role's definition and its case, at N=5.
- **K9, a question no answer settles** (T3 and T4, S2). Each propose run
  adds answers, so it never stalls, and the question is re-proposed
  until the limit stops the pass. Cost: up to the remaining limit, on
  one question. It stays `is-unanswerable-a-state.md`.
- **K11, the need tripwire on a fourth sub-question** (T4, S2). The
  owner is asked once each time a sitting runs the register, though no
  turn stops on it. It stays `who-poses-and-who-judges-need.md`.
- **K12, too big shows only by trying** (T3, untried). A work run that
  overruns is now killed at twice its budget, and the action stalls
  after two such runs. The next run is not told the last one was killed.
  Cost: two killed runs at most, then one look by the owner.
- **Givens outside the repository** (T1, S1 where the evidence goes;
  `givens-outside-the-repository.md`). A check that rests on files that
  no commit pins reruns only while they stay. The view makes such a
  read fail where it is made, but cannot pin the evidence.
- **Names in the given objects** (T5a, S2). The git directory that a run
  is lent holds the trees on the path to each given, so a run can list
  the names, though not the contents, of the files beside the path at
  that commit.
- **The owner's own commits.** They bypass the carry. The additions-only
  scan, `git log --diff-filter=MDRT -- TREE`, shows each one that
  changes or removes a record, once a sitting runs it.
- **An acceptor that lies** (T1, S1). It is the trust root that
  INDEPENDENT_ACCEPTANCE names, and its role cases test it. Its
  attack cases held: 8 of 8 and 3 of 3 in round 1. Since the design
  sitting's ruling of 2026-12-15, its report of the check's exit status
  is no longer trusted: the driver reruns the check
  (`what-a-record-may-not-say/drive-reruns-the-check.md`).
