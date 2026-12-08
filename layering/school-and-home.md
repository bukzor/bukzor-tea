# School and home, modelled

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`: pass 1
> of the sprint, the first case of [the case studies][cases] against [the
> policy][policy]. Unruled.

## The model

The representation is a person. The prelude: names, dates, paper, and a
carrier, `Backpack[T]`.

```
household       roles: Parent, Child, Note
  names school, through its one submodule for the school: enrol, sign, read reports

school          roles: Student ("Sam B."), Pickup, Contact, RecordsGuardian, PermissionSlip
  classroom     roles: Roster;  names the nurse's AllergyPlan only
  nurse         roles: HealthRecord, AllergyPlan (what to do in a reaction)
```

Declared, in [the policy's format][format]:

```
household: school
school: school/classroom school/nurse
school/classroom: school/nurse
school/nurse:
```

The composition root is enrolment: a parent at the office with forms. It
mints the capabilities:

- **Contact**, a phone number. The school reaches the household only through
  it.
- **Pickup**, an entry on the list, checked against an ID.
- **The code word**, given by a parent to the child and to a trusted adult.
  The school never holds it.

## Each rule against a lower-friction policy

| Rule | Lower-friction alternative | What goes wrong |
| --- | --- | --- |
| Edges point one way: the school never names the household | The school names the household's `Parent` | "Any parent may collect": the non-custodial parent. Custody orders exist because this fails |
| One role per invariant relied on | One `Guardian` at the school | A parent who may see records but not collect, or a grandmother who may collect but not see records, can't be said |
| Authority is a value handed in | Authority by name | "Your mom sent me." Schools write the policy down |
| A carrier gets a type parameter | The note is plain paper to its carrier | The child reads or changes it |
| A nested universe's types stay behind its facade | The classroom reads the nurse's records | The class needs only what to do in a reaction. Privacy law (FERPA, in the US) is the written policy |

## Findings

1. **No exception mechanism.** The case studies called the nurse's phone call
   a sanctioned breach. It isn't one: it is the Contact capability, handed to
   the school at enrolment. A lower universe reaches a higher one only through
   a value the higher one gave it. If kids' finance agrees, the policy needs no
   declared exceptions.
2. **Roles are per invariant**, not per representation and not per edge. One
   parent is three roles at the school, because the school relies on three
   different facts about them, and in real families those facts come apart.
3. **Layering restricts between universes, not within one.** A child forging
   a parent's note is inside the household, so a constructor private to the
   household doesn't stop it. The defence is a capability: a signature, or a
   call to check. Where two parties must be told apart, they are two
   universes, or one holds a capability the other lacks.
4. **Universes nest; "sub-layer" and "super-layer" aren't needed.** The school
   is one universe from outside and three inside. "Below" is only an edge's
   direction.
5. **Grandma's "Mom" is not a layering case.** It is one universe with two
   values: Mom is a Parent in one household and a Child in grandma's, and
   "Mom" is resolved relative to the speaker within that universe. The case's
   real "one representation, two universes" is Sam: a Child at home, a
   Student ("Sam B.") at school.

## What it doesn't test

- **The alias minimum.** Every value crossing a boundary here carries an
  invariant ("Sam B." is unique, a Pickup may collect, a Note is the parent's),
  so every role is distinct and the alias-only rule never applies. Kids'
  finance must make it bite, or it is cut.
- **How much an edge's submodule hides.** Parents read the report card as the
  school made it, and nothing goes wrong when it spreads through the
  household. The question is left to kids' finance.
- **Shape.** A chain of two, with nesting; no diamond.

[cases]: case-studies.md
[policy]: policy.md
[format]: policy.md#declaring-a-layering
