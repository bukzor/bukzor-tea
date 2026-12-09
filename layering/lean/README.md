# Which rules bear which benefit, proved in Lean

> [!DRAFT] agent-authored 2026-12-09 by unit 001 of [the follow-ups][plan], a
> sub-agent of the session `python-layering`. Unruled.

[The benefits page][benefits] says which rules of [the policy][policy] bear
which benefit, and that each rule named is needed. This directory checks that
in Lean 4: each benefit is stated over a small model of a layering, proved
from the rules its arrow names, and each rule is shown needed by a
counter-model that keeps the other rules and loses the benefit.
[`check.sh`][check] rebuilds it all (Lean 4 v4.36.0, no Mathlib, about three
seconds), and fails on any `sorry` or warning.

Five benefits are proved and one half-benefit is shown unproved. Three of
those five are true only as reworded, and two arrows name the wrong rules.

## What the proofs found

1. **ALONE is false as worded, for every layer above a binding.** Such a
   layer is built and checked with the foreign system its binding binds,
   which is no layer: in kids' finance, bank and parent need `toybank`
   through the binding. What holds: *a layer is built and checked with the layers
   it reaches, plus the foreign systems that the bindings among them bind;
   none of those reaches it back.* This also needs one fact that no rule
   gives: a foreign system names none of our layers. A plugin host that
   imports our code by name would break it.
2. **CONTAINED is true, and the proof gives it a limit of two edges.** A
   change to a layer `m` can break only the layers that declare `m`, and the
   layers that declare some `a` where `a` declares `m` and passes its types
   on. Nothing three edges away can break. The page's comment (`c`, `a`,
   `m`) is no counter-model: every rule holds in it. It shows instead that
   the second clause can't be dropped.
3. **PASS_OR_WRAP only matters where a facade can carry a type it never
   writes.** Where every type in a signature is written out, SKIP alone gives
   PASS_OR_WRAP, because writing the type names its layer. Without
   PASS_OR_WRAP, Python's `def f(): return b.g()` passes on a type from a
   layer it never names, and the chain of possible breakage then has no
   length limit.
4. **In kids' finance, wrapping can't contain anything.** Both variants keep
   the rules. Every layer that declares iou or store also declares money.
   iou and store still pass money's Amount on through their exits. The
   layers a change to money can break are exactly money's declarers in both
   variants. The measurement found the same thing in code.
5. **WIRING is false as worded for a test layer.** A test layer sees what its
   layer sees (TEST_INHERITS), so its tests name layers it never declares.
   WIRING holds exactly for every other layer. For a test layer, what it
   declares is within what its tests name, which is within what it sees.
6. **ONE_FACE needs OWN_TYPES, and its arrow doesn't name it.** Without
   OWN_TYPES a strict layer re-exports another's name, and two facades give
   it. Only half of STRICTIFY_ONE is used, "a system has one binding". The
   other half, "a binding binds one thing", bears nothing here.
7. **FOREIGN_DECLARED is false as worded, at the world side and the root.**
   The world side may name anything (MAY_NAME), and kids' finance's root
   names `toybank` itself, so a change to the bank's system can break the
   root, which holds none of the binding's types. The benefit holds for the
   strict layers and the bindings. What it uses is "only the system's one
   binding declares it", which is STRICTIFY's "the one place that names it"
   together with STRICTIFY_ONE. BINDINGS, which the arrow names, isn't used.
8. **No rule bears "a layer's tests run with nothing above the layer
   present".** A test layer may declare a layer above the one it tests, and
   no rule forbids that. If the claim only means the tests *can* run that
   way, it rests on REQUESTS and is not about the graph. If it is a
   guarantee, the policy needs a rule. *A test layer declares nothing that
   reaches its layer, besides the layer itself* would do: with ACYCLIC it
   bears the claim.

## Per benefit

Each statement is in prose, with the Lean name that proves it. A name is
under `Policy.`, in the file of the same name in [`Policy/`][src].

### ALONE <- ACYCLIC SKIP ONLY_LAYERS ([`Alone.lean`][alone])

The model: things code can mention, some of them layers; a layer's declared
edges; what each thing's code names; which binding binds which system. What a
layer needs is what it names, what those name, and so on.

- `Alone.alone`: under ACYCLIC, SKIP, ONLY_LAYERS (a binding may name its
  system too), and the fact that a foreign system names no layer of ours,
  every layer has ALONE as reworded in finding 1.
- `Alone.alone_as_worded_off_the_bindings`: for a layer that neither is nor
  reaches a binding, ALONE holds as the page words it.
- `Alone.alone_as_worded_fails_above_a_binding`: a layer, a binding it
  names, and the binding's system. Every rule holds, and the layer needs the
  system.
- Each rule bears one part:
  - `alone_needs_acyclic`: a layer that declares itself reaches itself back.
  - `alone_needs_skip`: a layer names another and declares nothing, so it
    needs a layer it doesn't reach.
  - `alone_needs_only_layers`: a layer names something that is not a layer
    and that no binding binds.

### CONTAINED <- SKIP PASS_OR_WRAP ([`Contained.lean`][contained])

The model: layers and types; each type has one home, the layer that made it.
A facade mentions types, written or inferred. A layer holds its own types,
and every type in the facade of a layer it names. A change to `m` can break
`c` when `c` names `m` or holds a type of `m`. This is the most a change
could reach. Which layers it does break depends on how they use the type
(GRADES).

- `Contained.contained`: under SKIP and PASS_OR_WRAP, the limit of two edges
  in finding 2.
- `Contained.contained_stop`: when no layer between `c` and `m` passes `m`'s
  types on, a change to `m` can break `c` only if `c` declares `m`.
- `Contained.pass_or_wrap_of_skip`: where every facade's types are written
  out, SKIP gives PASS_OR_WRAP.
- `Contained.handed_on_breaks_an_undeclaring_layer`: the page's example.
  Every rule holds, and a change to `m` can break `c`, which never declared
  `m`.
- `Contained.wrapping_stops_the_change`: the same, with `a` giving an opaque
  type of its own. The change can't reach `c`.
- `contained_needs_skip`: `c` calls `a` without declaring it, and holds the
  type `a` passes on.
- `contained_needs_pass_or_wrap`: `a` passes on, by inference, a type from
  `m`, a layer it never declares. `c` holds that type three edges from `m`.

### CONTAINED in kids' finance ([`KidsFinance.lean`][kids])

The layers, edges and facades of [kids' finance][finance], without the test
layers. Each test layer repeats its layer's list, so it is a declarer of
money exactly where its layer is one.

- `KidsFinance.passing_keeps_the_rules`, `wrapping_keeps_the_rules`: both
  variants keep SKIP and PASS_OR_WRAP.
- `KidsFinance.stop_never_applies`: every layer that declares iou or store
  declares money.
- `KidsFinance.wrappers_pass_money_on`: in the wrapping variant, iou and store
  still pass Amount on, through their exits (EXIT).
- `KidsFinance.breaks_exactly_the_declarers`: in either variant, a change to
  money can break exactly the layers that declare it. Those are iou, store,
  bank, child, parent and family. The binding, its interpreter and `toybank`
  are not among them. The measurement changed the source of money, bank and
  family; GRADES spared the rest.
- `KidsFinance.wrapping_contains_nothing`: the two variants can break the same
  layers.

### WIRING <- SKIP TEST_LAYER EDGE_USED ([`Wiring.lean`][wiring])

The model: layers and pieces of code. Each piece is covered by one layer's
declaration, mentions layers, and is a test or not. A layer's own code is the
pieces of its kind: tests for a test layer, everything else for any other
layer.

- `Wiring.wiring_as_worded`: where a test layer declares all its tests name,
  SKIP, TEST_LAYER and EDGE_USED give WIRING as worded.
- `Wiring.wiring`: under TEST_INHERITS, the statement in finding 5.
- `Wiring.wiring_as_worded_fails_under_test_inherits`: the child declares
  money, and the child's tests name both and declare neither. Every rule
  holds.
- `wiring_needs_skip`: code names a layer its owner doesn't declare.
- `wiring_needs_test_layer`: the Python's first cut. `host` declares
  `record`, and only host's tests name it.
- `wiring_needs_edge_used`: an edge that no code uses.

### ONE_FACE <- BINDINGS STRICTIFY_ONE ([`OneFace.lean`][oneface])

The model: layers, foreign systems and names. Each name has one home, a
layer or a system.

- `OneFace.one_face`: under OWN_TYPES, BINDINGS, and "a system has one
  binding", every name a facade gives is that layer's to give, and no two
  facades give one name.
- `one_face_needs_own_types`: a strict layer re-exports another's name.
- `one_face_needs_bindings`: a binding gives another system's name.
- `one_face_needs_one_binding_per_system`: two bindings of one system. This
  model keeps "a binding binds one thing", so that half bears nothing.

### FOREIGN_DECLARED <- BINDINGS STRICTIFY_ONE CONTAINED ([`ForeignDeclared.lean`][foreign])

- `ForeignDeclared.foreign_declared`: when only the system's one binding
  declares it, a change to the system can break only the binding, and the
  layers that declare the binding while it passes the system's types on.
- `ForeignDeclared.foreign_declared_fails_at_the_root`: in kids' finance,
  `family` can be broken by a change to `toybank` and doesn't declare the
  binding. `world/toybank` declares `toybank` too.

### TESTED_BELOW, its graph half ([`TestedBelow.lean`][tested])

- `TestedBelow.nothing_above_needs_a_rule`: the tests of `l` declare `u`, and
  `u` declares `l`. The graph is acyclic and every edge is declared, yet `u`
  is present when `l`'s tests run.
- `TestedBelow.nothing_above`: with the rule proposed in finding 8 and
  ACYCLIC, nothing a test layer reaches reaches its layer.

## Not modelled

- DETERMINED, BOUNDED, ROLE_HOLDS and the second half of TESTED_BELOW need a
  model of effects or of values, and none was built.
- BY_OPERATIONS is about what code does with a value, so it isn't a graph
  fact. It is the reason kids' finance broke less than CONTAINED allows.
- ENFORCED, AMEND_ONE and HAIRBALL are about checkers, shipping and size, and
  have no statement in this model.

## What the policy didn't answer

- **What a layer needs, to be built and checked.** Taken here as what it
  names, followed transitively. This includes what a binding's system names.
- **Whether a foreign system can name our layers.** Taken as never, and
  stated as an assumption beside ALONE.
- **Which types a layer holds.** Taken as its own types and every type in the
  facade of a layer it names. A type parameter that is only carried isn't
  modelled, so this can count too many.
- **Whether a facade "names" a type it only infers.** Taken as no, which is
  why PASS_OR_WRAP is a rule of its own here (finding 3).
- **What a test layer's "own code" is.** Taken as its tests. A tested layer's
  own code is everything else its declaration covers.

[plan]: ../followups.md
[benefits]: ../benefits.md
[policy]: ../policy.md
[finance]: ../kids-finance.md
[check]: check.sh
[src]: Policy/
[alone]: Policy/Alone.lean
[contained]: Policy/Contained.lean
[kids]: Policy/KidsFinance.lean
[wiring]: Policy/Wiring.lean
[oneface]: Policy/OneFace.lean
[foreign]: Policy/ForeignDeclared.lean
[tested]: Policy/TestedBelow.lean
