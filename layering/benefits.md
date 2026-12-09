# What the layering policy buys, as claims

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, in the
> notation of `Skill(llm-claims)`, with one departure: an arrow here is
> entailment (BEARS). A label not stated here (ACYCLIC, SKIP, REQUESTS) is a
> rule of [the policy](policy.md).

A bare benefit is proved in [a small Lean model](lean/README.md), with a
counter-model for each rule its arrow names. A benefit held `?+`
is reasoned on paper, and such a proof is what would close it.

> [!@bukzor] 2026-12-09, sensatim: the proofs that hold stay in Lean, and no
> new Lean is written until the policy settles. New modelling, nesting first,
> starts in plain Python, as the scorer's does (PLAIN_PYTHON in
> `/measure/formalization.md`).

## Terms

- **Declares**: an edge written in a layer's declaration.
- **Reaches**: declares, taken transitively.
- **Names**: a layer's code mentions a definition of another layer.
- **Holds**: a layer has a value whose type another layer defines, whether or
  not it names that layer.
- **Foreign**: a non-strict system.
- **Dependents**: a layer's dependents are the layers that reach it.
- **Untyped**: said of anything that can be changed without the type checker
  knowing. A **typed** change is one it reports.

## The claims

* BENEFITS+: what the policy buys, each benefit resting on the rules that bear it -- ontology: benefit, bears, counter-model, declares, reaches, names, holds, foreign
  * WANTED!: the benefits the owner holds as goals, under the owner's names for them: HERMETIC, DETERMINISTIC, STRONG_BOUNDARIES, ONE_OWNER (one owner to answer for each name), WIRING_DECLARED, BLAST_RADIUS (a limited blast radius), AMEND_ONE (amending one thing ships one unit), and TESTED_WITHOUT_DEPENDENTS
  * BEARS+: `B <- R S` says the rules R and S bear the benefit B. B holds in every layering that keeps R and S, and each is needed: some layering keeps the others, drops that one, and loses B (its counter-model). The policy's own arrows say what motivated a rule; these say what a rule delivers
  * ENFORCED <- BEARS BUILD_FAILS CHECKER_REPORTS: a host has a benefit as far as its checker enforces each rule that bears it. A rule held by review alone (STRICTIFY_ONLY) bears its benefits by review alone
  * HERMETIC <- ACYCLIC SKIP ONLY_LAYERS: a layer is read, built and checked with the layers it reaches, the foreign systems that the bindings among them bind, and nothing else; and none of those reaches it back -- certified([`lean/check.sh`](lean/check.sh), `Policy.Hermetic.hermetic` and a counter-model per rule, Lean 4 v4.36.0)
    * FOREIGN_BLIND?!: a foreign system names none of our layers. Foreign is by conformance, not authorship: a strict layer somebody else wrote is a layer. The proof of HERMETIC assumes this and no rule gives it; a non-strict system that imports our code by name, a plugin host, would break it
    * // counter-models: with a cycle, a layer reaches the layers above it. Without SKIP's "nothing is reached without a declaration", what a layer needs can't be read from its declaration. Without ONLY_LAYERS, it needs things that are no layer
  * TESTED_WITHOUT_DEPENDENTS <- ACYCLIC TESTS_NAME_NO_DEPENDENT: a layer's tests run without its dependents present: nothing a test layer reaches is a dependent of its layer -- certified([`lean/check.sh`](lean/check.sh), `Policy.TestedWithoutDependents.tested_without_dependents` and a counter-model per rule, Lean 4 v4.36.0)
    * TESTS_NAME_NO_DEPENDENT!: it is a guarantee: a test layer declares nothing that reaches its layer, besides the layer itself. With ACYCLIC it bears the benefit
    * // the model takes TEST_LAYER as given. Without it, what the tests need is declared as the layer's own, and HERMETIC's set grows (the Python's first cut: `host: record`)
    * TESTED_WITHOUT_EFFECTS?+ <- REQUESTS TEST_LAYER: a layer's tests perform no effect. A model of effects would close it, and none is built
      * // counter-model: without REQUESTS, a test performs the effect or patches it out
  * DETERMINISTIC?+ <- REQUESTS ONLY_LAYERS STRICT_ONLY: what a layer does is a function of its inputs and the answers to its requests. So a run replays from its record, and one interpreter can stand in for another (ROOM)
    * // the trusted base: a binding names a foreign system, and no checker holds that its body performs nothing. FEW keeps that base small, and BINDINGS_NAME makes it one listing
    * // open against it: CALLABLE. A performer handed into strict code as an authority makes what the layer does depend on what it performs. OBSERVATION and MEMO ask the same of a write and a cache, which change no result
    * STRONG_BOUNDARIES?+ <- DETERMINISTIC SKIP AUTHORITY: the effects a layer can ask for are those whose requests it can construct: of the layers it declares, and of what it is handed as a value
      * // counter-model: without AUTHORITY, an authority is reached by name from anywhere
  * BLAST_RADIUS!: what a change can break is limited, and readable from the declarations. Broken means its acceptance tests would fail, written or not: a layer that keeps the type checker content and makes its users sad is broken. The benefit has two parts, the untyped and the typed
    * BLAST_UNTYPED?+ <- HERMETIC STRONG_BOUNDARIES: an untyped change to a layer can break only its dependents. A layer runs with what it reaches and nothing else (HERMETIC), and one layer's effects meet another's only through a root, which reaches both (STRONG_BOUNDARIES). The limit is every dependent, at any distance, and no rule draws it tighter. A model with behaviour in it would close this; the Lean has none
    * BLAST_TYPED <- CONTAINED BY_OPERATIONS FOREIGN_DECLARED: a typed change is reported by the type checker, and only in the layers the three claims below allow: nothing three edges away
      * // CONTAINED and FOREIGN_DECLARED are read from the declarations, given each facade's types. BY_OPERATIONS is not: it rests on what code does with a type (GRADES), so it narrows the limit and the declarations alone don't show it
    * // neither part bounds a change inside one layer (WITHIN)
    * CONTAINED <- BLAST_RADIUS SKIP PASS_OR_WRAP: a change to what a layer gives out can break only the layers that hold its types: those that declare it, and those that declare a layer which declares it and passes its types on. Nothing three edges away can break. It stops at any layer that gives an opaque type of its own and no way back to the lower type (EXIT) -- certified([`lean/check.sh`](lean/check.sh), `Policy.Contained.contained` and a counter-model per rule, Lean 4 v4.36.0)
      * // PASS_OR_WRAP is needed only where a facade can carry a type it never writes: Python's `def f(): return b.g()` passes on a type from a layer it never names, and then the chain has no limit. Where every type in a signature is written out, SKIP gives PASS_OR_WRAP
      * // `c` declares `a`, and `a` declares `m`. A function of `a` returns a type of `m`, and `c` reads a field of the result: a change to `m` breaks `c`, which never declared `m`. Had `a` wrapped it, the change would stop at `a`
      * // which layers are handed a type is computable from the facades; EXPOSED would have each layer say so
      * // measured in kids' finance: the stop never applied. Every layer above a wrapping one declared the wrapped layer too and took the way back (EXIT), so both variants broke in the same 7 files
    * BY_OPERATIONS?+ <- BLAST_RADIUS GRADES: a layer that uses only a lower type's public operations is untouched by a change to its representation, whoever's name the type goes by
      * // measured in kids' finance: the move to yen changed `money`, the one layer that read the field, and the code that names a coin; `iou`, `store`, `child` and `parent` were untouched, wrapped or not
    * FOREIGN_DECLARED <- BLAST_RADIUS STRICTIFY STRICTIFY_ONE CONTAINED: among strict layers and bindings, a change to a foreign system breaks only the layers that hold its binding's types: only the system's one binding names it. The world side and a root may name the system itself (MAY_NAME), and break with it -- certified([`lean/check.sh`](lean/check.sh), `Policy.ForeignDeclared`, Lean 4 v4.36.0)
      * // counter-model: with two bindings of one system, declaring one says nothing of who holds the system's types through the other
      * // a layer that wants to outlast the system's changes declares a strict layer above the binding, which gives out types of its own; the binding itself adds nothing (STRICTIFY_ONLY)
  * ONE_OWNER <- OWN_TYPES BINDINGS STRICTIFY_ONE: every type has one name and one home: a facade gives out only types its layer made, and a foreign system's types are given out by its one binding. Of STRICTIFY_ONE it uses "a system has one binding", and not "a binding binds one thing" -- certified([`lean/check.sh`](lean/check.sh), `Policy.OneOwner`, Lean 4 v4.36.0)
    * // counter-models: without OWN_TYPES, `a` re-exports `m`'s type, which then has two names and reads as `a`'s. Without STRICTIFY_ONE, a system's types have two bindings for homes
  * WIRING_DECLARED <- SKIP OWN_TYPES TEST_LAYER EDGE_USED: the listing is the naming relation: a layer declares another exactly when its own code names it. A test layer is the exception, since it sees what its layer sees (TEST_INHERITS): what it declares is within what its tests name, which is within what it sees -- certified([`lean/check.sh`](lean/check.sh), `Policy.WiringDeclared`, Lean 4 v4.36.0)
    * // SKIP gives "names, so declares", and each host's checker enforces it. EDGE_USED gives "declares, so names", by a second tool: `host: record` passed every check the Python's first cut ran
    * // counter-model: without OWN_TYPES, `a` re-exports `m`'s type, and `c` names it by importing `a` alone. A checker of imports passes `c`, which names a definition of `m` and doesn't declare it
  * ROLE_HOLDS?+ <- ROLE_PER_INVARIANT GRADES REACH_IN: outside the layer that defines a role and the layers declared to reach into it, every value of that role satisfies its invariant: only that layer's facade makes one, and a value made past the facade never leaves a reaching layer as that role
    * // counter-model: without GRADES, a layer above builds or inspects the value by its representation
  * AMEND_ONE?+ <- TOGETHER: amending any layer, or its world side, ships one unit: that layer's and its world side's, and no other layer's
    * // a binding is the case where the layer is a foreign system's one binding (STRICTIFY_ONE): amending how that system is bound or performed ships its binding and the binding's world side, and nothing else. In Python, PAIR and POOL say so for the standard library
    * // reasoned on paper. A model of shipping units would close it, as the other benefits are: each layer and its world side in a unit, TOGETHER as the rule that no unit holds two layers' interpreters, and the counter-model of one unit holding every interpreter (the pool TOGETHER rejects)
  * RECUT?+ <- SPAN ONE_NAME: a type moved among the layers a public interface spans, or a layer inside it split or merged, breaks only the interface, since its users name only it
    * // counter-model: without SPAN, the programs declare `core` and `derived` and name their types there; moving `Machine` from one to the other breaks each program that names it
    * // the interface can give out every name its users need, since the types are made inside its layer (OWN_INSIDE). A model of nesting would close it; the Lean is one flat graph
    * // a layer that nests layers and draws on them, with one facade, is such an interface to them (NESTING)
  * BY_NAME?+ <- NAMESPACE BINDINGS_NAME: every name of a layer says its standing: strict, a binding and of what, or the world side. A reader and a gate know it at every import, with nothing to look up; Python's runtime package and gate key on it (NAME_SAYS)
    * // counter-model: with standing written in each layer's declaration, a gate reads the declaration and a reader looks it up
    * // [the probe of `python/tea`](python-tea.md) priced NAMESPACE there as a rename of the host and its six importers; this is what the rename buys
  * ROLES_READ?+ <- ALIAS: where one type holds several roles on one side, a reader tells the roles apart at every signature that mentions them. A checker sees through an alias, so the scorer of what a reader must resolve is the evidence
    * // counter-model: in kids' finance, with all three bare `Amount`, a reader of `pay(Amount, Amount) -> Amount` can't tell which argument is which
  * HAIRBALL? <- HERMETIC RECUT SIZE WITHIN NESTING CHEAP: whether the goal's "a ball of hair can't form, by construction" asks for more than the ledgers can claim. Between layers it holds by construction: no layer reaches back to one that reaches it (HERMETIC), so no tangle crosses a declared boundary. Inside one layer nothing holds it: one fat layer is legal (SIZE), and nothing inside it is restricted (WITHIN). What the policy offers there is a way out and no bar: a layer's inside can be cut into layers under every rule (NESTING), each cheap (CHEAP), its users untouched (RECUT). More would take a rule on a layer's size or on its inside, which SIZE and WITHIN decline; that fork is the owner's
  * UNCLAIMED?+: two rules bear no benefit of their own. NESTING: a layer that nests layers, with one facade, is a public interface to them, so what it buys is SPAN's (RECUT); what nesting adds is that a contained layer is a layer under every rule. PLATFORM: it is STRICTIFY and ONLY_LAYERS for the platform's own library, which a reader might take to be exempt, so it bears theirs there (FOREIGN_DECLARED, ONE_OWNER, and AMEND_ONE through TOGETHER). Every other rule bears a benefit: SPAN bears RECUT; NAMESPACE, BY_NAME; ALIAS, ROLES_READ; OWN_TYPES, ONE_OWNER and WIRING_DECLARED
