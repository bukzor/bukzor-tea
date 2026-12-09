---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - layering/probe-and-cases.kb/CLAUDE.md
  - layering/policy.md
  - layering/benefits.md
  - layering/case-studies.md
  - layering/school-and-home.md
---

# School and home: a foreign system and an effect

**Parent:** <https:../probe-and-cases.md> (wave 1)

## Problem Statement

School and home is one of the policy's two small cases, kept in a domain a
seven-year-old knows. It is a static model on paper: nothing happens in it,
and every layer is ours. The policy has since gained effects as requests
(REQUESTS, ROOT), bindings for systems that are not ours (STRICTIFY,
BINDINGS), tests as layers (TEST_LAYER), and a per-edge choice between
passing a lower type on and wrapping it (PASS_OR_WRAP). The case is to carry
them (FOREIGN_IN_CASES). The reader is the owner, deciding whether those
claims hold up in a domain they can judge by common sense.

Rework `layering/school-and-home.md`, whole, on paper (no code), so that it
says what holds now:

- **Something happens.** Pick the effects the domain really has (a child is
  released to an adult; a parent is phoned) and model each as a request that
  a layer emits and the layer above interprets. Say what the root is, and
  what a test of each layer answers in place of the world.
- **The change event is run.** Pickup moves from a paper list to an app the
  school buys. The app is somebody else's: a foreign system, reached through
  a binding. Walk the change through the model: which layers are touched,
  which are not, and why. Do it twice where a layer passes a lower type on:
  once passed on, once wrapped, and say what each costs here.
- **Each claim it bears on**, for and against, by label: at least REQUESTS,
  BINDINGS, STRICTIFY_ONLY, STRICTIFY_ONE, FEW, PASS_OR_WRAP, AUTHORITY, and
  the benefits CONTAINED, FOREIGN_DECLARED, DETERMINED, BOUNDED. Apply the
  friction test (FRICTION) to each rule the change leans on: what goes wrong
  under a lower-friction policy, in this domain's terms.
- **What the policy didn't answer.**

Keep what the page already establishes where it is still true; the page's
earlier findings are cited by `policy.md` (roles at school, the forged note,
the pickup list as a capability). Keep the domain honest: if a policy rule
has no natural counterpart at a school, say so; that is a finding.

**Scope (only these files):** `layering/school-and-home.md`, this file.

## Steps

Read at `2e441fc`.

- [x] Rework `layering/school-and-home.md`: the model with its effects, root
  and tests; the change event, passed on and wrapped; each claim; the gaps
  (`f4ca0d6`)
- [x] Record, commit

## Decisions

- **The pickup list is a layer of its own from the start**, `school/pickup`,
  so that the event can replace a layer of ours by a binding
  (FOREIGN_IN_CASES). A layer is cheap on paper, and the list is a distinct
  thing at a school (the clipboard at the curb).
- **A register layer below the school's others**, holding `Student` and
  `Contact`: the old model had the classroom's roster and the nurse's calls
  naming types defined above them, which ACYCLIC forbids.
- **The root is a layer `day`**, above the household and the school: the
  household names the school but never runs a dismissal, so it can't be what
  interprets the school's requests.
- **"Passed on" deletes the pickup list.** A layer that only gave out the
  vendor's types would be a second binding (STRICTIFY_ONE); passing on is
  then the binding replacing the layer, and the school passing the vendor's
  sign-out record on to the families.
- **The binding emits requests; its interpreter is `bkz.world.carline`.**
  Gaps both, listed in the page.
- **Test layers appear in the listing as `X[test]`.** The policy gives no
  spelling; listed as a gap.
- **The old table's facade row became a capability row**, since PROMISE makes
  a facade no limit; and the two "doesn't test" items the policy has since
  settled (the alias, a module per edge) were dropped or restated.

## Open Questions

- Whether an empty request type per layer from the start (to make a first
  effect free) is worth proposing; the page lists it as a gap only.
- Whether the root should appear in the listing at all: it is outside
  `bkz.strict`, and the page lists it.

## Final report

No checks to run: the unit is on paper. Every claim the brief named is in the
page's table, with a case against it; the friction test is applied to each
rule the change leans on.

Deviations: the before-model gained two layers (pickup, register) and a root,
for the reasons above. Results live only in `layering/school-and-home.md`:
the findings head the page, the variants are under "The change event", the
gaps under "What the policy didn't answer".

Evidence the coordinator may want first: INTERPRET supported in a second
domain; REQUESTS's real price (a first effect propagates to the root, like
function colouring) and real buy (outage and drill have an owner);
STRICTIFY_ONLY supported by the offline-copy temptation; AUTHORITY's trust
base grows to a foreign system's answers; PROMISE forces privacy onto
capabilities.

What I would now remove or simplify: the two friction tables could merge
into one, if the owner doesn't need the static rules kept apart from the
change's.
