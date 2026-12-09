# Layers within layers: what a layer's inside is, and who it is for

> [!DRAFT] agent-authored 2026-12-09 by the session `layers-within-layers`,
> from [its brief](layers-within-layers.brief.md), in the notation of
> `Skill(llm-claims)`. Each `?` is for the owner to rule. A label not stated
> here is [the policy](policy.md)'s, [its Python lowering](python-claims.md)'s
> or [the benefits](benefits.md)'. `python/` read at `723c4c3`.

## Measured first

- The programs (`ask`, `book`, `canvas`, `counter`) name only `tea` and
  `browser`.
- Code beside `tea/` that is no program names the inner layers directly. The
  performer `web.py` names `core`'s `Give`. The programs' tests name `core`'s
  `Running`, `host`'s `Host`, `Performer` and `run`, and `record`'s `replay`,
  `Monitor` and `monitoring`. The tool
  `traces.py` names nine modules of `core`, `host` and `record`.
  `traces_test.py` names `Machine` from `tea.core.core`, so `Machine` reaches
  code outside `tea/` under two names.
- No layer is the inside of anything for every reader. `derived` is reached
  only through `tea`. `core`, `host` and `record` each have readers outside.
- Within each package of `tea/`, the modules import without a cycle (44
  modules, 85 edges; `trash/layers-within-layers/module_cycles.py`).

So the owner's "not separate layers (or at least not to upstream users)" is
exact: a layer's inside depends on who is reading.

## The understanding

* INSIDE?: what a layer contains is its inside, and every rule holds there as
  anywhere. The inside differs only in who reads it: its authors, who change it
  in one commit. Outside readers are the ones a facade makes a promise to
  (PROMISE). No rule is added for an inner layer and none is waived.
  * // so "which rules apply inside" has the answer "all". What weakens inside is
    the cost of a change: an inner facade is amended with its callers, and
    REACH_IN is never needed there
* UNIT? <- INSIDE TOGETHER: the boundary that hides an inside is the unit, what
  ships and changes together (TOGETHER): a distribution, a crate, an npm
  package, a Lake package. Every host already has these two grains, each with
  its own controls: a Rust crate and its modules, a Java module and its
  packages, an npm package's `exports` and its files, a Python distribution and
  its packages. An inner layer is declared in its unit's table and costs no
  unit of its own
  * // this replaces NEST_LOWER+: an inner layer is never needed apart from its
    unit, since no outside reader may name it. LAYER_COST is paid once per unit,
    and a layer inside a unit costs a line, which is CHEAP
  * // an inner layer may hold layers of its own (NESTING), under the same rule.
    The unit is the level the host enforces; deeper levels are held by the table
    and a lint
* FACES? <- UNIT PROMISE ROOM: a unit gives out one or more of its layers, each a
  face written for one kind of reader: writing a program, running one, testing
  one. Its inside is the layers it gives to no reader outside. A layer keeps one
  facade, and a unit has one face for each kind of reader
  * // ROOM forces a running face: an interpreter a user writes needs what the
    reference interpreter needs, so the reference one cannot rely on the inside
* OWN_IS_THE_UNITS? <- UNIT OWN_TYPES: under OWN_TYPES a type counts as a layer's
  own if it is made anywhere in the layer's unit, as Rust's orphan rule counts
  per crate. A face gives out types made anywhere in its unit, inside included.
  To give out a type made in another unit, a layer still needs a newtype
* ONE_NAME? <- UNIT FACES ONE_OWNER RECUT: ONE_OWNER holds for each vantage. From
  outside a unit, each type the unit gives out has one name, the one its face
  gives, so no two faces give out the same name. Inside the unit, a type's one
  name is its home layer's. This is what earns RECUT: a type moved inside the
  unit breaks no outside reader, because none named its home
  * // counter-model, measured today: `traces_test.py` names `tea.core.core.Machine`.
    Moving `Machine` out of `core` breaks it, though `tea.Machine` is unchanged
* MODULE? <- WITHIN HAIR_WITHIN: a file (in Python, a plain module) is the host's unit of text, not a layer,
  and within a layer the files import without a cycle. A check can hold that,
  so it closes HAIR_WITHIN. Nothing else holds a file. A Python subpackage,
  declared, is an inner layer under every rule (INSIDE), which is the reason
  `tea`'s subpackages already keep the rules among themselves: each reaches a
  sibling only through its facade `{pkg}/{pkg}.py` or, from tests and testing,
  its testing group, along edges `layering.py` declares (measured at `723c4c3`). The owner asked whether submodules should
  be inner layers, "with the effect of normalizing, rationalizing the way tea's
  submodules treat each other. Otherwise they seem to be following our
  strict-layer rules for no reason." In Python a layer is a
  package with the facade `{pkg}/{pkg}.py` (the owner's PUBLIC_INTERFACE
  pattern). A plain module is never a layer
  * // "should Python submodules be layers?" Only packages, and only when
    declared. If every module were a layer, one type universe could not span two
    files, and each file would need a facade
  * // the owner, 2026-12-09, of a declared subpackage as an inner layer: "it
    seems pretty settled"; "it's just that definition hadn't caught up to
    practice"
* GROUP_FACADE? <- INSIDE REIFY DECLARED_ONCE: a layer `X` holds any number of
  named groups, each a layer with its own edges (DECLARED_ONCE). The namespace
  `X.G` holds the public interface of the group `G` of `X`, and whoever
  declares that group names only what `X.G` holds. A group with no public
  interface has no such namespace: `tests`, which nobody declares. The layer's
  own code is one of its groups, `testing` is another, and a reader kind that
  needs more than the layer's own interface (running a program, testing one)
  gets a group, so FACES may need no word of its own
  * // the owner, of this claim stated for testing alone: "overfit, no?
    generalize 'testing' to all N?"; and of its form: "`{pkg}.{group}` holds the
    public interface of that package-group layer", which "nicely fits having no
    such file where there's no such public interface", in "language-agnostic
    terms of namespaces, not python files"
  * // in Python `X.G` is the module `X/G.py`, and the layer's own group is named
    for the layer, `X.X` (the owner's PUBLIC_INTERFACE: `tea/tea.py`, since
    importing `X` itself runs `X/__init__.py` on the way to any submodule). A
    host without that cost may spell the layer's own interface `X`
  * // At `723c4c3`, `core` and `host` each hold a `fixtures.py` (shared example
    machines and events) beside a `testing.py` (what a test is written with),
    both in the testing group, and other layers name `core.fixtures` directly.
    The owner: renaming `fixtures.py` to `testing.py` "would provide nice
    symmetry. or perhaps even a policy". The rename alone collides, since both
    files exist: the fixtures move behind `testing.py`, or into it
* WORLD_IN_UNIT? <- UNIT TOGETHER REFERENCE: X's world side ships in X's unit,
  since the host changes with the core. It is an inner layer whose standing is
  world, and its face is the root's. Its inside is its authors' to cut, and
  mirroring the strict side's inside is no rule. `bkz.strict.X` and
  `bkz.world.X` are two faces of one unit. That answers NAMESPACE's "whether
  separate or separable": separable, and mechanically
* WORDS? <- NAMES: "unit" is already the policy's word for what ships (DECLARED_ONCE,
  REIFY); "face" is the new word for what a unit gives out. On "layer" against
  "strict layer": call the world side X's **interpreter**, as REFERENCE already
  does. Then "layer" means a strict one and nobody need say "strict layer".
  There are three kinds, each with a line in the listing: layers, bindings and
  interpreters. This rewords WORLD_SIDE!, which is the owner's

## The collisions, answered

- **The public interface.** `tea.Machine` is `tea`'s own, since the type was
  made in its unit (OWN_IS_THE_UNITS). OWN_NAMES dissolves. SPAN becomes "a
  span is a unit's face". PUBLIC_INTERFACE and OWN_TYPES both stand.
- **A role alias.** It is not answered by nesting, and it needs no answer from
  it. A role is a type of its own (the policy's Terms). So the store's `Price`
  is the store's role, and the store may give it out. An alias that only
  renames another layer's role (`Amount = money.Amount`) is a re-export, and
  OWN_TYPES forbids it.
- **The world side.** It is one layer in tea's unit, with its own face, and it
  follows no nesting (WORLD_IN_UNIT). The probe's `bkz/world/tea/core`
  mirrors the strict side by choice, not by rule.
- **What is checked.** Every rule at every level (INSIDE). The unit's boundary
  adds ONE_NAME: outside readers name only faces.
- **A Python submodule.** A package is a layer when declared, and a module never
  is (MODULE).
- **A ball of hair within a layer.** Between modules, closed by the acyclic
  check (MODULE). Within a module, nothing holds it. That is SIZE's, and the
  scorer's.

## What would change

In `python/tea`, if each `?` is ruled for:

- `layering.py` declares tea's faces and holds code beside `tea/` to them; it
  now lets that code name any group but a layer's tests. It also gains the
  module-cycle check, which passes today.
- Faces for running and for testing a program: modules of `tea`'s own, beside
  `tea.py`, whose names are disjoint from it. `web.py`, the programs' tests and
  `traces.py` (or `traces.py` declared inside the unit, as a tool) import from
  them. The inner facades stay as they are, for inside readers.
- `tea.py`'s 14 re-exports stand. No newtype is needed.

In the Lean model, which today is one flat graph:

- A unit per layer, and faces. PROJECT: if each unit is collapsed to a node,
  the result is a flat layering under the same rules, so HERMETIC, CONTAINED,
  ONE_OWNER, WIRING_DECLARED and FOREIGN_DECLARED hold between units by the proofs
  already done.
- RECUT, proved: a change inside a unit that keeps its faces breaks no layer
  outside it, with ONE_NAME's counter-model.

## Open

The owner ruled on 2026-12-09, and [the policy](policy.md) holds it: a face
per kind of reader (GROUP_FACADE), a type made anywhere inside a layer is its
own (OWN_INSIDE, from OWN_IS_THE_UNITS), and the recommendation below, which
drops UNIT (INSIDE, ONE_NAME; NEST_LOWER in [the Python's](python-claims.md)).
What stays open:

- Each `?` above, for the owner. None is ruled. The owner's words of
  2026-12-09 stand on MODULE ("seems pretty settled") and shaped GROUP_FACADE;
  the session ended there, at their word: "i think we're done here".
- The one decision the rest hangs from: who outside `tea` may reach its inner
  layers. The owner's intent is that they are implementation details to
  upstream users; `web.py`, the programs' tests, `traces.py` and
  `traces_test.py` name them directly, and the last two reach past `core`'s
  facade to `loop` and `par`. Three answers: `host` and `record` are layers
  beside `tea`; those readers go through `tea`'s own interface; or `tea` gives
  each kind of reader a group (GROUP_FACADE).
- [!DRAFT] this session's recommendation, 2026-12-09, unruled: drop UNIT as the
  boundary that hides. A layer's inside is the layers it holds, hidden from
  everything outside it at every depth, and a type made anywhere inside a layer
  is its own. That gives OWN_IS_THE_UNITS and ONE_NAME for `tea` without the
  noun, and answers the next item "yes". What ships together is then only the
  Python lowering of an outermost layer. UNIT, FACES and WORLD_IN_UNIT above
  are still written the earlier way.
- GROUP_FACADE's cost in `python/tea`, which is `python-rationalize`'s: `core`
  and `host` each hold `fixtures.py` beside `testing.py`, and other layers name
  `core.fixtures`.
- Whether an inner layer's own inside is hidden from its siblings, or the unit
  is the only boundary that hides. INSIDE says the first. No case in hand
  tests it, because `tea` is one level deep.
- What tea's faces are named, and whether `traces.py` is inside the unit.
- Unchanged by this account: GRADES, REFLECTION, CALLABLE, OBSERVATION and MEMO.
