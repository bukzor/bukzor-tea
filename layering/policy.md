# A layering policy, apart from any language

> [!DRAFT] agent-authored 2026-12-07 by the session `python-layering`. The
> owner skimmed its first form ("smells right"); nothing here is ruled. Their
> rulings that shape it are quoted in [the brief][brief]: friction must buy
> more than it costs, and the policy is a spec lowered to each language. To be
> worked against the [case studies][cases].

## Terms

- **Representation**: what a value is made of (`int`, `str`, bytes).
- **Role**: one meaning of a representation; a type of its own.
- **Universe**: a group of roles and the code over them, with one facade.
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
universe that handles a higher one's values takes them as type parameters.

**Meaning.** What a universe may do with a value it holds, by its type:

| Held as | May |
| --- | --- |
| a type parameter, unbounded | carry it |
| a type parameter bounded by a protocol it declares | the protocol's operations |
| an opaque type from below | carry it, call its public operations |
| a closed sum of its own roles | inspect it fully, exhaustively |
| `object`, told apart at run time | anything: the breach |

A value from another universe crosses a boundary under a name of this side's:
an alias at least. A distinct type is required where the role carries an
invariant the code relies on (an open fd, an escaped string, a value in
range), since there a bare value slipping in breaks something silently.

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
  buys re-exports and no simplicity; a dense DAG is then measured, not
  forbidden.
- How much an edge's submodule must hide of the other universe's types.
- Whether "sub-layer" and "super-layer" belong in the ontology. Roles may make
  them unneeded: one lower layer used two ways is two roles over one
  representation.
- What construction cannot prevent: a flat, dense DAG.

[brief]: ../.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md
[cases]: case-studies.md
