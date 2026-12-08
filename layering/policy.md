# A layering policy, apart from any language

> [!DRAFT] agent-authored 2026-12-07 by the session `python-layering`. The
> owner skimmed its first form ("smells right"); nothing here is ruled. Their
> rulings that shape it are quoted in [the brief][brief]: friction must buy
> more than it costs, and the policy is a spec lowered to each language. To be
> worked against the [case studies][cases].

## Terms

- **Representation**: what a value is made of (`int`, `str`, bytes).
- **Role**: one meaning of a representation; a type of its own.
- **Universe**: a group of roles and the code over them, with one facade. It
  may contain universes; outside it, only its facade is named.
- **Edge**: "may name". The universes and their edges form a DAG, declared in
  one file.
- **Capability**: an effectful authority (a clock, a file, the network),
  passed as a value, never imported.

The owner's image, a gesture rather than a proposal: each layer a package,
reaching another layer only through a single-purpose submodule for that layer.
So each edge is one such submodule, `ls` shows the wiring, and the submodule
is where this layer says what the other's values mean to it.

## Two axes

**Naming.** A universe names only its own code, the facades its edges allow,
and a prelude of pure representations (`int`, `str`, tuples, dataclasses).
Effectful parts of the standard library and effectful builtins (`open`,
`print`, `time.time`, `random`) are universes too, named only by the
composition root, which is outside the DAG and hands capabilities in. A lower
universe that handles a higher one's values takes them as type parameters, and
reaches a higher one only through a value it was given, so no exception to the
DAG is ever declared ([school and home][home], finding 1). Peers that exchange
values without naming each other meet through a universe both name, and the
composition root wires them.

**Meaning.** What a universe may do with a value it holds, by its type:

| Held as | May |
| --- | --- |
| a type parameter, unbounded | carry it |
| a type parameter bounded by a protocol it declares | the protocol's operations |
| an opaque type from below | carry it, call its public operations |
| a closed sum of its own roles | inspect it fully, exhaustively |
| `object`, told apart at run time | anything: the breach |

An edge's submodule hides the other universe's type exactly where this side
interprets it. Where this side relies on an invariant that the other's type
doesn't carry (an open fd, an escaped string, a debt owed to me), the
submodule gives a distinct type, constructed only there, so the check happens
once ([kids' finance][finance], finding 1). One role per invariant, so one
value may hold several roles on one side. Elsewhere the other's type passes
through under its own name. An alias is added only where one type holds
several roles on this side (a price, a payment, change), and it serves the
reader, since a checker sees through it. Invariants between values (payment ≥
price) are left to run-time checks, except in a dependently typed language.

Layering restricts between universes, not within one. Two parties that must be
told apart are two universes, or one holds a capability the other lacks.

## Declaring a layering

One file, one line per universe: its path, a colon, the universes it may name.
A path is a package path; a nested universe is named from outside its parent
only through the parent's facade.

```
household: school
school: school/classroom school/nurse
school/classroom: school/nurse
school/nurse:
```

## Lowering

| Rule | Python | TypeScript | Rust | Lean 4 |
| --- | --- | --- | --- | --- |
| Role, transparent | `type Fd = int` | `type Fd = number` | `type Fd = i32` | `abbrev` |
| Role, distinct | `NewType` | a branded type | `struct Fd(i32)` | `structure` |
| Facade | `_private`, a lint | `exports`, a lint | `pub(crate)`, the compiler | `private`, the compiler |
| Capability | a lint over names | a lint | a lint | `IO` in the type |

Lean 4's `def` is between the first two rows: unfolded by unification, not by
instance search.

## Open

- A strict chain or a relaxed DAG. The agent's lean: relaxed, since strictness
  buys re-exports and no simplicity ([kids' finance][finance], finding 5); a
  dense DAG is then measured, not forbidden.
- Whether "sub-layer" and "super-layer" belong in the ontology. The agent's
  lean, from [school and home][home]: no. Nesting and an edge's direction say
  it all.
- What construction cannot prevent: a flat, dense DAG.

[brief]: ../.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md
[cases]: case-studies.md
[home]: school-and-home.md
[finance]: kids-finance.md
