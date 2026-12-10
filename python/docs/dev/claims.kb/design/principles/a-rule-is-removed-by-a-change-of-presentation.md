---
label: PRESENTATION
standing: agent
why:
  - ../goals/simpler-not-smaller.md
  - ../owner-goals/cares.md
  - ../owner-goals/formal.md
  - kinds-are-counted-and-folded.md
  - one-duty-per-kind.md
  - a-concern-lives-at-the-highest-level-that-can-address-it.md
  - solve-the-class-not-the-case.md
  - what-churns-is-deferred.md
---

# A rule is removed by a change of presentation

A design is presented as kinds of thing and the rules relating them. A change
of presentation keeps what the design means and changes which kinds and rules
are written down. A rule that names several kinds is eliminated when some
presentation makes it hold by construction, and localized when it is stated
once and its other statements are derived. Elimination is preferred to
localization, and localization to a rule stated several times.

> [!DRAFT] agent-authored 2026-12-08 by the session `python-reader`, at the
> owner's request to it ("please amend the python design claims, with !TODO
> where you present future direction"), and landed here by
> `python-rationalize`; vetoable. The draft:
> `/python/.claude/postbox/from/python-reader/000-change-of-presentation-amendments.md`.
> The owner adopted the term in asking for this claim.

The moves, and the principle that already names each:

| Move | What it does | Named by |
| --- | --- | --- |
| fold | two kinds become one | FOLD_KINDS |
| cut | one kind becomes two | ONE_DUTY |
| lift or lower | a rule moves to another layer | LEVEL_OF_CONCERN |
| generalize | a special case becomes an instance | GENERIC_NOT_SPECIAL |
| restrict | a kind is narrowed so the rule has nothing to say | none yet |
| re-represent | an encoding in which the rule holds by construction | TYPES_CARRY_BOUNDS, for the type checker alone |
| drop or defer | the capability that needs the rule goes | DEFER_CHURN, MINIMAL |

Each move is weighed as a fold is: try it, and ask what goes wrong. A rule
that no move eliminates is a finding: say which two needs it is the seam
between ([COMPOSITE_IS_A_MACHINE][] has the one found so far).

FORMAL_AND_FAST names no move. A formal statement and its fast
implementation are two representations of one layer, so a rule that leaves
one and stays in the other has not moved between layers.

> [!@bukzor] 2026-12-10, session `simple-f11n`, of a formal statement and its
> implementation: "those are (meant to be) two representations of \"the
> same\" layer."

The principles in the table came first, and the owner ruled on most of them;
this claim rests on them and would be revisited if they fell, so they are its
`why:` and it is none of theirs.

The general theory, of any design, is a ledger of its own: the skill
`formalize`, `claims.kb/presentation.md` (bukzor-agent-skills `3dc145d`),
whose move claims cite this ledger's for examples. It is no `why:` of this
claim: this one rests on the rulings made here, and would stand if that
theory were reworded.

[COMPOSITE_IS_A_MACHINE]: ../architecture/a-composite-is-a-machine.md
