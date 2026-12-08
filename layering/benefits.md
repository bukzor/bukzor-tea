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
  * ENFORCED+ <- BUILD_FAILS CHECKER_REPORTS: a host has a benefit as far as its checker enforces each rule that bears it. A rule held by review alone (STRICTIFY_ONLY) bears its benefits by review alone
  * ALONE?+ <- ACYCLIC SKIP ONLY_LAYERS: a layer is read, built and checked with the layers it reaches and nothing else, and none of those reaches it back
    * // counter-models: with a cycle, a layer reaches the layers above it. Without SKIP's "nothing is reached without a declaration", what a layer needs can't be read from its declaration. Without ONLY_LAYERS, it needs things that are no layer
    * TESTED_BELOW?+ <- ALONE REQUESTS TEST_LAYER: a layer's tests run with nothing above the layer present and no effect performed
      * // counter-models: without REQUESTS, a test performs the effect or patches it out. Without TEST_LAYER, what the tests need is declared as the layer's own, and ALONE's set grows (the Python's first cut: `host: record`)
  * DETERMINED?+ <- REQUESTS ONLY_LAYERS STRICT_ONLY: what a layer does is a function of its inputs and the answers to its requests. So a run replays from its record, and one interpreter can stand in for another (ROOM)
    * // the trusted base: a binding names a foreign system, and no checker holds that its body performs nothing. FEW keeps that base small, and BINDINGS_NAME makes it one listing
    * BOUNDED?+ <- DETERMINED SKIP AUTHORITY: the effects a layer can ask for are those whose requests it can construct: of the layers it declares, and of what it is handed as a value
      * // counter-model: without AUTHORITY, an authority is reached by name from anywhere
  * CONTAINED?+ <- SKIP HOLD_DECLARED: a change to what a layer gives out can break only the layers that declare it. It fails under the policy as it stands, which lacks HOLD_DECLARED
    * // counter-model: `c` declares `a`, and `a` declares `m`. A function of `a` returns a type of `m`. `c` reads a field of the result without naming `m`, so SKIP asks no declaration of it, and a change to `m` breaks `c`
    * CONTAINED_REACH?+ <- SKIP: the weaker form that holds today: a change to a layer can break only the layers that reach it
    * HOLD_DECLARED?: whether a layer declares every layer whose types it holds, which extends SKIP from naming to holding. It bears CONTAINED; it costs a declaration for each type that passes through, and a check that no host is yet shown to have
    * // INTERPRET bears it another way: where the layer between gives out its own type, the upper layer holds nothing of the lower
  * FOREIGN_DECLARED?+ <- BINDINGS STRICTIFY_ONE CONTAINED: a change to a foreign system breaks only the layers that declare its binding. The binding gives out the system's own types, so a change to the system is a change to what the binding gives out
    * // counter-model: with two bindings of one system, declaring one says nothing of who holds the system's types through the other
    * // a layer that wants to outlast the system's changes declares a strict layer above the binding, which gives out types of its own; the binding itself adds nothing (STRICTIFY_ONLY)
  * ONE_FACE?+ <- BINDINGS STRICTIFY_ONE: every name a facade gives out is that layer's to give (READS_TRUE), a foreign system's names included: they are its one binding's
  * WIRING?+ <- SKIP TEST_LAYER EDGE_USED: the listing is the naming relation: a layer declares another exactly when its own code names it
    * // SKIP gives "names, so declares", and each host's checker enforces it. EDGE_USED gives "declares, so names"
    * EDGE_USED?: whether an edge that a layer declares and never uses is reported. READS_TRUE asks for it and no check does it: `host: record` passed every check the first cut ran
  * ROLE_HOLDS?+ <- ROLE_PER_INVARIANT GRADES: outside the layer that defines a role, every value of that role satisfies its invariant, since only that layer's facade makes one
    * // counter-model: without GRADES, a layer above builds or inspects the value by its representation
  * AMEND_ONE?+ <- TOGETHER STRICTIFY_ONE: amending how one foreign system is bound or performed ships one unit
  * HAIRBALL?: what statement of the goal's "a ball of hair can't form, by construction" survives SIZE. ACYCLIC keeps hair from forming between layers; one fat layer is legal, and inside it nothing is restricted (WITHIN). CHEAP removes the reason to merge and forbids nothing
  * UNCLAIMED?: which benefit each of these rules bears, since no benefit above names them: SPAN, NAMESPACE, NESTING, ALIAS, PLATFORM. Each bears one not yet stated here, or is a candidate to go
