# What the layering policy buys, as claims

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, in the
> notation of `Skill(llm-claims)`, with one departure: an arrow here is
> entailment (BEARS). A label not stated here (ACYCLIC, SKIP, REQUESTS) is a
> rule of [the policy](policy.md).

Every benefit is reasoned on paper and held `?+`. What closes one is a proof
in a small Lean model (layers, and the four relations below), with a
counter-model for each rule its arrow names.

## Terms

- **Declares**: an edge written in a layer's declaration.
- **Reaches**: declares, taken transitively.
- **Names**: a layer's code mentions a definition of another layer.
- **Holds**: a layer has a value whose type another layer defines, whether or
  not it names that layer.
- **Foreign**: a non-strict system.

## The claims

* BENEFITS+: what the policy buys, each benefit resting on the rules that bear it -- ontology: benefit, bears, counter-model, declares, reaches, names, holds, foreign
  * BEARS+: `B <- R S` says the rules R and S bear the benefit B. B holds in every layering that keeps R and S, and each is needed: some layering keeps the others, drops that one, and loses B (its counter-model). The policy's own arrows say what motivated a rule; these say what a rule delivers
  * ENFORCED <- BEARS BUILD_FAILS CHECKER_REPORTS: a host has a benefit as far as its checker enforces each rule that bears it. A rule held by review alone (STRICTIFY_ONLY) bears its benefits by review alone
  * ALONE?+ <- ACYCLIC SKIP ONLY_LAYERS: a layer is read, built and checked with the layers it reaches and nothing else, and none of those reaches it back
    * // counter-models: with a cycle, a layer reaches the layers above it. Without SKIP's "nothing is reached without a declaration", what a layer needs can't be read from its declaration. Without ONLY_LAYERS, it needs things that are no layer
    * TESTED_BELOW?+ <- ALONE REQUESTS TEST_LAYER: a layer's tests run with nothing above the layer present and no effect performed
      * // counter-models: without REQUESTS, a test performs the effect or patches it out. Without TEST_LAYER, what the tests need is declared as the layer's own, and ALONE's set grows (the Python's first cut: `host: record`)
  * DETERMINED?+ <- REQUESTS ONLY_LAYERS STRICT_ONLY: what a layer does is a function of its inputs and the answers to its requests. So a run replays from its record, and one interpreter can stand in for another (ROOM)
    * // the trusted base: a binding names a foreign system, and no checker holds that its body performs nothing. FEW keeps that base small, and BINDINGS_NAME makes it one listing
    * BOUNDED?+ <- DETERMINED SKIP AUTHORITY: the effects a layer can ask for are those whose requests it can construct: of the layers it declares, and of what it is handed as a value
      * // counter-model: without AUTHORITY, an authority is reached by name from anywhere
  * CONTAINED?+ <- SKIP PASS_OR_WRAP: a change to what a layer gives out can break only the layers that hold its types: those that declare it, and those handed its types by a layer that passes them on. It stops at any layer that gives an opaque type of its own and no way back to the lower type (EXIT)
    * // `c` declares `a`, and `a` declares `m`. A function of `a` returns a type of `m`, and `c` reads a field of the result: a change to `m` breaks `c`, which never declared `m`. Had `a` wrapped it, the change would stop at `a`
    * // which layers are handed a type is computable from the facades; EXPOSED would have each layer say so
    * // measured in kids' finance: the stop never applied. Every layer above a wrapping one declared the wrapped layer too and took the way back (EXIT), so both variants broke in the same 7 files
  * BY_OPERATIONS?+ <- GRADES: a layer that uses only a lower type's public operations is untouched by a change to its representation, whoever's name the type goes by
    * // measured in kids' finance: the move to yen changed `money`, the one layer that read the field, and the code that names a coin; `iou`, `store`, `child` and `parent` were untouched, wrapped or not
  * FOREIGN_DECLARED?+ <- BINDINGS STRICTIFY_ONE CONTAINED: a change to a foreign system breaks only the layers that hold its binding's types. The binding gives out the system's own types, so a change to the system is a change to what the binding gives out
    * // counter-model: with two bindings of one system, declaring one says nothing of who holds the system's types through the other
    * // a layer that wants to outlast the system's changes declares a strict layer above the binding, which gives out types of its own; the binding itself adds nothing (STRICTIFY_ONLY)
  * ONE_FACE?+ <- OWN_TYPES BINDINGS STRICTIFY_ONE: every type has one name and one home: a facade gives out only types its layer made, and a foreign system's types are given out by its one binding
    * // counter-models: without OWN_TYPES, `a` re-exports `m`'s type, which then has two names and reads as `a`'s. Without STRICTIFY_ONE, a system's types have two bindings for homes
  * WIRING?+ <- SKIP OWN_TYPES TEST_LAYER EDGE_USED: the listing is the naming relation: a layer declares another exactly when its own code names it
    * // SKIP gives "names, so declares", and each host's checker enforces it. EDGE_USED gives "declares, so names", by a second tool: `host: record` passed every check the Python's first cut ran
    * // counter-model: without OWN_TYPES, `a` re-exports `m`'s type, and `c` names it by importing `a` alone. A checker of imports passes `c`, which names a definition of `m` and doesn't declare it
  * ROLE_HOLDS?+ <- ROLE_PER_INVARIANT GRADES REACH_IN: outside the layer that defines a role and the layers declared to reach into it, every value of that role satisfies its invariant: only that layer's facade makes one, and a value made past the facade never leaves a reaching layer as that role
    * // counter-model: without GRADES, a layer above builds or inspects the value by its representation
  * AMEND_ONE?+ <- TOGETHER STRICTIFY_ONE: amending how one foreign system is bound or performed ships one unit
  * HAIRBALL?: what statement of the goal's "a ball of hair can't form, by construction" survives SIZE. ACYCLIC keeps hair from forming between layers; one fat layer is legal, and inside it nothing is restricted (WITHIN). CHEAP removes the reason to merge and forbids nothing
  * UNCLAIMED?: which benefit each of these rules bears, since no benefit above names them: SPAN, NAMESPACE, NESTING, ALIAS, PLATFORM, OWN_TYPES. Each bears one not yet stated here, or is a candidate to go. [The probe of `python/tea`](python-tea.md) met two as costs with nothing bought: NAMESPACE as a rename, and OWN_TYPES against the public interface's re-exports
