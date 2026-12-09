# School and home, modelled

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering` and its
> sub-agent for unit 002: the first case of [the case studies][cases] against
> [the policy][policy], on paper. Unruled.

What this case finds, before the detail:

- Under the change event, wrapping the vendor's types in a layer of the
  school's own keeps the families, the classroom and the nurse untouched, now
  and at every later change of vendor; passing them on reaches the families.
  The school relies on facts the vendor's record lacks, so wrapping is right
  here, as INTERPRET predicts.
- Effects as requests (REQUESTS) cost something the change makes visible: the
  pickup list gains its first effect, so every layer that calls it changes,
  up to the root. What that buys is real at a school: the question "the app
  is down at 3:00, now what?" has an owner, and a practice dismissal releases
  no child and alerts no parent.
- A binding stays small because the one thing tempting it to add meaning, an
  offline copy of the list, is exactly a decision the school must own
  (STRICTIFY_ONLY holds).
- Privacy can't rest on a facade, since a facade is a promise and no limit
  (PROMISE). At a school it rests on a capability, as privacy law already
  has it.

## The model

The representation is a person. The prelude: names, dates, paper, and a
carrier, `Backpack[T]`.

```
household       roles: Parent, Child, Note, CodeWord
school          roles: PermissionSlip, RecordsGuardian, ReportCard, SignOut
                requests: Release(Student, Pickup), Call(Contact, Reason)
  register      roles: Student ("Sam B."), Contact (a phone number)
  pickup        roles: Pickup (an entry on the list, checked against an ID)
  classroom     roles: Roster
  nurse         roles: HealthRecord, AllergyPlan; requests: Call(Contact, Symptom)
```

Declared, in [the policy's format][format], with test layers marked `[tests]`:

```
day: household school
household: school
school: school/classroom school/nurse school/pickup school/register
school/classroom: school/nurse school/register
school/nurse: school/register
school/pickup: school/register
school/register:
school/drill: school/register
school[tests]: school school/drill school/register
school/nurse[tests]: school/nurse school/register
school/pickup[tests]: school/pickup school/drill school/register
```

The register is the enrolment form: every layer in the school that names a
child names a `Student` from it, so it sits below them all. The school names
it directly as well, a skip edge (SKIP).

**Something happens.** A school has two effects a seven-year-old knows: a
child is released to an adult at the curb, and a parent is phoned.

- At 3:00, `school.dismiss(Student, an adult, their ID)` asks the pickup
  list, which answers purely from paper, and emits `Release(Student, Pickup)`,
  or, with no entry, `Call(Contact, "nobody to collect Sam B.")` and keeps the
  child at the office. When a `Release` is answered "done", the school writes
  a `SignOut`.
- In a reaction, the nurse emits `Call(Contact, Symptom)`, answered "reached,
  with the parent's reply" or "no answer"; on no answer it moves down the
  contacts. The school passes the nurse's calls on.

The school's strict layer is its written policy, the binder at the office.
Who carries out its requests is the staff: their hands at the curb and the
office phone. That is the school's reference interpreter, `bkz.world.school`
(REFERENCE).

**The root is the day**, a layer no other names (ROOT). It runs the
dismissal and has the staff perform its requests. The household names the
school (to enrol, sign a slip, read a report card or the sign-out sheet) but
never runs the dismissal, so it never interprets the school's requests.
"The layer above" in REQUESTS is whoever calls the code that emits them.

**Tests answer in place of the world** (TEST_ROOT). Each is a root that
answers requests from a script, and none of the tested layer's dependents is
present (TESTED_WITHOUT_DEPENDENTS):

- The nurse's test answers the first `Call` "no answer" and the second
  "reached", and checks that the nurse worked down the list.
- The school's test is a practice dismissal: an adult who is not on the list
  must produce a `Call` and no `Release`, and no child moves.
- `school/drill` is the school's testing (TESTING): a pretend class with pretend
  families, used by the school's and the pickup list's tests.

The phone needs no binding. Strict code holds a `Contact`, a number the
school wrote down from a form; only the interpreter dials it, and the world
side may name anything (MAY_NAME).

**Enrolment mints the capabilities** (AUTHORITY): a `Contact`; an entry on
the pickup list, checked against an ID; and the code word, given by a parent
to the child and to a trusted adult, which the school never holds.

## The change event: pickup moves to an app

The school buys a pickup app from a vendor; call it Carline. The office
enters the list into it; at the curb, staff look the arriving adult up on a
tablet and mark the child released. The app is somebody else's system, so
strict code reaches it through its binding, `bkz.bindings.carline`, which
gives the app's own types (`carline.Student`, with the vendor's id for Sam,
`carline.Authorization`, `carline.ReleaseRecord`) and turns the app's calls
into request values (`carline.Fetch`, `carline.MarkReleased`). Its reference
interpreter talks to the vendor's servers with the school's account key: a
capability the root holds, which no strict layer ever sees.

The layer between is the pickup list. The change is walked twice.

### Wrapped: the pickup list stays, rebuilt over the binding

```
day: household school bindings/carline
school/pickup: school/register bindings/carline
school/drill: school/register bindings/carline
(every other line as before)
```

`pickup.may_collect` keeps its facade and gives the school's own `Pickup`, as
it did on paper. Inside, it asks the app and translates once: the vendor's
id for Sam to "Sam B.", an `Authorization` to a `Pickup`, checked against the
custody notes in the register, which the vendor never sees. The list now has
an effect, so it emits requests: `pickup.Request`, its own type, carrying a
`carline.Fetch`.

- **Touched**: the binding (new); the pickup list's insides; the school, by
  one line, since its request type gains the pickup list's; the root, which
  wires the vendor's interpreter; the pickup list's tests and the drill, whose
  pretend app answers `carline.Fetch` from a table.
- **Untouched**: the household, the classroom, the nurse, the register, the
  school's dismissal rules and its sign-out sheet.
- **At the next change** (the vendor renames "car tag", or the district
  switches vendors): the binding is replaced whole (OVERRIDE), and the pickup
  list's translation, the drill and the root's wiring change. Nothing else.
- **What it costs**: the translation, written now whether or not a switch ever
  comes; and every feature the school bought the app for beyond a list (the
  "two minutes away" alert, the adult's photo) needs a name in the pickup
  list's facade before the school can use it.

### Passed on: the binding replaces the pickup list

```
day: household school bindings/carline
household: school bindings/carline
school: school/classroom school/nurse school/register bindings/carline
(school/pickup is gone; the rest as before)
```

A pickup list that gave out the vendor's types and added nothing would be a
second binding of one system (STRICTIFY_ONE), so it goes. The school reads
`carline.Authorization` itself, maps the vendor's id to "Sam B." where it
needs to, and emits `carline.MarkReleased`. Its sign-out sheet becomes the
vendor's `ReleaseRecord`, passed on: the office hands parents the vendor's
printout. A household that reads it declares the binding, the type's own
layer (SKIP_TO_OWNER).

- **Touched**: the binding (new); the school's dismissal, wherever it reads a
  vendor field; the household, which gains an edge; the root; the school's and
  the household's tests; the pickup list, deleted.
- **Untouched**: the classroom, the nurse, the register.
- **At the next change**: the school, the household, and both their tests.
- **What it buys**: no translation, and every vendor feature at once.

Across the two, the wrap costs one module now and saves the families and the
school's dismissal rules at every later change. The school relies on two facts
the vendor's record doesn't carry: that "Sam B." is one child of this school,
and what the custody notes say. So the wrap is where it interprets (INTERPRET),
and kids' finance's verdict holds in a second domain.

### Two things neither variant changes

- **The root holds the vendor's types either way.** Performing a request is
  reaching the system, so whoever interprets `pickup.Request` opens it to a
  `carline.Fetch`. Wrapping contains a foreign system from the strict layers
  above, never from the root; that costs nothing, since the root is one place
  and the one where a binding is swapped.
- **Families who use the app themselves** (adding a grandmother, tapping "I'm
  here") declare the binding in both variants. A wrap contains what passes
  through it, never a system the layer above uses directly; and a change of
  vendor then means every family installs a new app, which is true.

## Each claim, for and against

| Claim | For | Against | Holds? |
| --- | --- | --- | --- |
| REQUESTS | The binder and the staff are a school's own split; a practice dismissal and an outage are both just answers | A layer's first effect changes every caller up to the root: the school's request type grows for a change inside the pickup list | Yes, with that price |
| BINDINGS | One place says what an `Authorization` means; nothing above the binding names Carline's SDK | The namespace has no school counterpart; a vendor contract is the nearest | Yes |
| STRICTIFY_ONLY | Every meaning tempted into the binding (an offline copy, the vendor id to "Sam B.") is a school decision and lands in a strict layer | None found | Yes |
| STRICTIFY_ONE | The staff tablet and the family app are one vendor's one system, so one binding; a contract per vendor is the school's counterpart | None found; a term with two vendors during a switch is two systems, two bindings | Yes |
| FEW | One binding, two world modules (the staff, the vendor's servers); the phone needs none | None | Yes |
| PASS_OR_WRAP | Both choices are real here, and they price differently (above) | Neither is free: the wrap delays every vendor feature | Yes |
| AUTHORITY | The account key is held by the root; a `Call` can reach only a `Contact` it was handed | Who may collect is now minted by the vendor's system and arrives as a request's answer: the trust base grows to whoever can edit the app | Yes, and a gap |
| CONTAINED | Wrapped, breakage stops at the pickup list; passed on, it reaches the families | It bounds breakage, not the cost of adopting a new feature | Yes |
| FOREIGN_DECLARED | The listing names exactly who holds the vendor's types: the pickup list (wrapped), the school and the household (passed on) | The edge from the pickup list is exposed to the root alone, which a per-edge mark (EXPOSED) can't say | Yes |
| DETERMINISTIC | A disputed release replays from the sign-out sheet and the app's answers, as schools do in custody disputes | The app's answer is whatever the vendor's servers said; replay needs the record of it | Yes |
| STRONG_BOUNDARIES | The school can ask for a release, a call to a contact it holds, or the app's records, and nothing else | None | Yes |

## Each rule the change leans on, against a lower-friction policy

| Rule | Lower-friction alternative | What goes wrong at the school |
| --- | --- | --- |
| REQUESTS | The pickup list calls the app directly | At 3:00 the app is down and no layer decided what happens. A practice dismissal hits the real app, marks real children released, and alerts their parents |
| STRICTIFY, BINDINGS | Each layer that wants the app reaches it its own way | The pickup list and the families read "authorized" differently (one ignores an end date); a change of vendor is hunted through both |
| STRICTIFY_ONLY | The binding keeps a cached list for outages | A grandmother removed at noon by a custody order collects at 3:00 from the stale copy. The fallback (this morning's printout, and a call for anyone added since) is the school's to decide |
| STRICTIFY_ONE | The staff and family halves are bound apart | Two notions of the vendor's student id; the listing no longer says who holds the system's types |
| OWN_TYPES, PASS_OR_WRAP | The pickup list gives out `Authorization` under its own name | It reads as the school's record (READS_TRUE fails), and a change of vendor breaks the families with no edge to warn them |
| AUTHORITY | School code holds the account key ambiently | Any layer, the classroom included, could mark a child released |
| TEST_LAYER | The pretend app lives inside the pickup list | It ships to the curb, and nothing stops a real dismissal from consulting it |
| FEW | A world module per convenience | More code that no checker holds and a person must read |

## The rules of the static model, against a lower-friction policy

| Rule | Lower-friction alternative | What goes wrong |
| --- | --- | --- |
| Edges point one way: the school never names the household | The school names the household's `Parent` | "Any parent may collect": the non-custodial parent. Custody orders exist because this fails |
| One role per invariant relied on | One `Guardian` at the school | A parent who may see records but not collect, or a grandmother who may collect but not see records, can't be said |
| Authority is a value handed in | Authority by name | "Your mom sent me." Schools write the policy down |
| A carrier gets a type parameter | The note is plain paper to its carrier | The child reads or changes it |
| Health records need a capability | The classroom may reach into the nurse's layer (REACH_IN) | A teacher reads a child's health record. Privacy law (FERPA, in the US) is a right of access, not an omission from a facade |

## Findings

1. **No exception mechanism.** The nurse's phone call is a request carrying
   the `Contact` capability handed to the school at enrolment, not a breach. A
   lower layer reaches a higher one only through a value the higher one gave
   it. Kids' finance agrees (NO_EXCEPTION).
2. **Roles are per invariant**, not per representation and not per edge. One
   parent is three roles at the school (may collect, may be called, may see
   records), because the school relies on three different facts about them,
   and in real families those facts come apart (ROLE_PER_INVARIANT).
3. **Layering restricts between layers, not within one.** A child forging a
   parent's note is inside the household, so a constructor private to the
   household doesn't stop it. The defence is a capability: a signature, or a
   call to check (WITHIN).
4. **Layers nest; "sub-layer" and "super-layer" aren't needed.** The school is
   one layer from outside and five inside. "Below" is only an edge's direction
   (NESTING).
5. **Grandma's "Mom" is not a layering case.** It is one layer with two
   values: Mom is a Parent in one household and a Child in grandma's, resolved
   relative to the speaker. The case's real "one representation, two layers"
   is Sam: a Child at home, a Student ("Sam B.") at school, and now a
   `carline.Student` in the vendor's system.
6. **Privacy is a capability, not a facade.** Since a facade promises and
   doesn't limit (PROMISE), what must not be read needs a capability, and the
   school already works that way.
7. **A wrap contains only what passes through it** (the families who use the
   app, and the root, above).

## What the policy didn't answer

- **Where a binding's interpreter lives, and that a binding emits requests.**
  This page puts the vendor's interpreter at `bkz.world.carline`, which would
  collide with a strict layer of that name; and has the binding emit requests
  rather than perform, which DETERMINISTIC's trusted base implies and no claim
  states.
- **A foreign system that only an interpreter reaches.** The phone needs no
  binding by MAY_NAME; STRICTIFY doesn't say so.
- **A layer's first effect.** It changes every caller up to the root. Whether
  each layer declares a request type from the start, empty and free as CHEAP
  would have it, is open.
- **Exposure per edge or per function.** The pickup list's edge to the binding
  is exposed to the root, which interprets its requests, and to no one else.
  EXPOSED marks edges.
- **Who may mint authority.** A foreign system's answer to a request can be a
  capability (an `Authorization`); AUTHORITY says how authority travels, not
  whose answers to trust.
- **How a test layer is written in the listing.** This page uses `[tests]`.

## What it doesn't test

- **The alias.** No value here holds several roles on one side, so ALIAS has
  nothing to decide; kids' finance carries it.
- **Shape.** The school's inside is a small diamond over the register; outside
  it, a chain with a skip edge.
- **The change event in code.** On paper, a layer costs nothing; kids'
  finance is where a layer's cost is counted (LOWERED).

[cases]: case-studies.md
[policy]: policy.md
[format]: policy.md#declaring-a-layering
