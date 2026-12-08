# A layering policy, apart from any language

> [!DRAFT] agent-authored 2026-12-07 by the session `python-layering`. The
> owner skimmed its first form ("smells right"); what they have ruled is
> marked `[!@bukzor]`. Their
> rulings that shape it are quoted in [the brief][brief]: friction must buy
> more than it costs, and the policy is a spec lowered to each language. To be
> worked against the [case studies][cases].
>
> Newer than this prose, and governing where the two differ: [the policy as
> claims][claims], which marks each line as the owner's, the agent's, open or
> derived.

## Applying it now

> [!DRAFT] agent-authored 2026-12-08, for a reader cutting a real tree before
> the sprint ends.

Not ready as a whole: it has not yet been lowered into any language, and four
questions are open (below). What is stable enough to apply:

- Each universe is a package with one facade; a nested package is a nested
  universe.
- Each edge is a submodule of the upper layer, named for the lower one
  (`household/school.py`), and only it imports the lower layer. No cycles.
  Nothing is reached implicitly: every edge is such a submodule.
- Effectful library parts and builtins only at the composition root, which
  hands capabilities in.
- A lower universe takes a higher one's values as type parameters; never
  `object` told apart by `isinstance` across a boundary.
- One role per invariant relied on.

Where a question is open, choose and record the choice: skip edges (the
owner's lean: none), how much an edge's submodule hides, aliases, and
declared exceptions.

**A public interface that spans layers** is a universe of its own, above
every layer it draws from. Its facade re-exports what its users need; they
name only it, and it adds no edges among the layers below.

**Enforcement in Python** is not settled; the lowering pass builds it. Until
then: import-linter's `layers` and `forbidden` contracts for the naming DAG
(its `layers` contract allows skips, so "no skips" needs a check over the
declared file); ruff's banned-API rule (`TID251`) to keep effectful modules
at the root, though whether it catches builtins such as `open` is unverified;
pyright for type parameters and `NewType`.

## Terms

- **Representation**: what a value is made of (`int`, `str`, bytes).
- **Role**: one meaning of a representation; a type of its own.
- **Universe**: a group of roles and the code over them, with one facade. It
  may contain universes; outside it, only its facade is named.
- **Edge**: "may name". The universes and their edges form a DAG. Each edge is
  declared by its submodule in the upper universe, and nowhere else.
- **Capability**: an effectful authority (a clock, a file, the network),
  passed as a value, never imported.

The owner's image, a gesture rather than a proposal: each layer a package,
reaching another layer only through a single-purpose submodule for that layer.
So each edge is one such submodule, `ls` shows the wiring, and the submodule
is where this layer says what the other's values mean to it. The agent adopted
it after the owner asked, of one file of edges, "per other-layer, yes?"
(2026-12-08); unruled.

## Two axes

**Naming.** A universe names only its own code, the facades its edges allow,
and a prelude of pure representations (`int`, `str`, tuples, dataclasses).
Effectful parts of the standard library and effectful builtins (`open`,
`print`, `time.time`, `random`) are universes too, named only by the
composition root, which is outside the DAG and hands capabilities in. A lower
universe that handles a higher one's values takes them as type parameters, and
reaches a higher one only through a value it was given. Whether that leaves
any need to declare an exception to the DAG is open; both cases had none
([school and home][home], finding 1). Peers that exchange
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

How much an edge's submodule hides, and where an alias is wanted, are held
open, to be decided on evidence by friction's cost and benefit ([!@bukzor]
2026-12-08, sensatim). The agent's candidates, from [kids' finance][finance]
(findings 1, 2):

- The submodule hides the other universe's type exactly where this side
  interprets it: where this side relies on an invariant the other's type
  doesn't carry (an open fd, an escaped string, a debt owed to me), it gives a
  distinct type, constructed only there, so the check happens once. One role
  per invariant, so one value may hold several roles on one side. Elsewhere
  the other's type passes through under its own name.
- An alias only where one type holds several roles on this side (a price, a
  payment, change). It serves the reader; a checker sees through it.

The evidence splits. Whether a boundary is a role (does this side interpret
the value?) is language-neutral, and so is the benefit: the failures are the
domain's. The cost of a distinct type is per language (a Python `NewType`
loses its role under arithmetic; a Rust newtype forwards its operations by
hand; a TypeScript brand needs a cast; a Lean `structure` needs projections),
so whether a role is lowered distinct or as an alias may differ by language.
An alias costs about nothing anywhere and helps only a reader, so the scorer
of what a reader must resolve is its evidence.

Invariants between values (payment ≥ price) are left to run-time checks,
except in a dependently typed language.

Layering restricts between universes, not within one. Two parties that must be
told apart are two universes, or one holds a capability the other lacks.

## Declaring a layering

The tree declares it: within universe U, only `U/V` imports universe V. An
edge's submodule is named for a universe outside U; a nested universe is a
subpackage of U, named from outside only through U's facade. (Undecided: how a
listing tells the two apart when a name could be either.)

A checker reads the tree and prints the layering, one line per universe: its
path, a colon, the universes it may name. That listing is what other tools
read.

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

- Whether a declared edge may skip a layer that another path already reaches.
  The owner's lean ([!@bukzor] 2026-12-08, sensatim): require transitive
  relations to be explicit, which is safer if perhaps onerous, since softening
  later is easy and hardening later is hard; helpers and conventions may ease
  the burden.
- Whether any exception to the DAG must be declarable. Both cases had none;
  untested: tests, debuggers, and middleboxes that read several layers (NAT's
  application-level gateways).
- Whether the composition root is self-similar (the owner asked, 2026-12-08).
  The agent's candidate: a universe's effects are values of a request type it
  declares; the universe above interprets them in its submodule for it, either
  purely or as requests of its own; the topmost universe's submodule for the
  world interprets them with real effects. Every universe is then the root of
  the tree below it, and "the composition root" is only the topmost one. In
  Python, generators (`t = yield from now()`), whose request-to-reply pairing
  the checker can't tie; in Lean, an indexed request type ties it exactly.
- What construction cannot prevent: a flat, dense DAG.

Ruled ([!@bukzor] 2026-12-08): "sub-layer" and "super-layer" are not in the
ontology; universes nest, and "below" is an edge's direction. The second
language for lowering is Lean 4.

[brief]: ../.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md
[cases]: case-studies.md
[claims]: policy-claims.md
[home]: school-and-home.md
[finance]: kids-finance.md
