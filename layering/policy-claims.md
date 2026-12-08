# The layering policy, as claims

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, in the
> notation of `Skill(llm-claims)`. A trailing `!` records the owner's ruling,
> sensatim; `+` is the agent's choice, in force unless vetoed; `?` is open
> (`?+` and `?!` while the agent or the owner works from an answer); a bare
> claim follows from what its `<-` names. [The prose][policy] is older: where
> the two differ, this file is the newer, and the prose is folded into it when
> the pass closes.

The owner rules by editing a sigil in place, or in chat by label.

* LAYERING+: a layering policy apart from any language -- ontology: layer, edge, role, representation, capability, root, facade, request
  * GOAL!: layers are type universes with restricted access to one another's types, such that reasoning per universe is simplified and a ball of hair can't form, by construction ([the brief][brief], Context)
  * FRICTION!: a rule's friction must buy more than it costs; the test is "what goes wrong under a lower-friction policy?"
  * NEUTRAL!: the policy is a spec apart from any language, lowered to Rust, Lean 4, TypeScript, Python and more
  * LISTED!: a consequence is listed where its derivation takes work a reader is unlikely to do readily
  * ACYCLIC <- GOAL: edges ("may name") between layers form no cycle. Two layers that name each other can't be reasoned about one at a time
    * KNOT <- ACYCLIC: a higher layer may define recursion among lower layers' types as members (`X = Sequence[X] | B.a | B.c`). A lower type needs a parameter only where it must itself contain the recursion, since it can't name the higher type
    * MERGE <- ACYCLIC: types that must name each other sit in one layer
    * SIZE+ <- MERGE: the policy puts no pressure on a layer's size or a graph's density; one fat layer and a flat dense graph are both legal, and [the scorer][scorer] is what weighs them
    * SKIP?! <- FRICTION: every transitive relation is explicit, with no edge skipping a layer, since softening later is easy and hardening is hard. A lowering with a change event, counting what the change touches under each policy, would close it
  * PRELUDE! <- ACYCLIC: a prelude every layer may name freely is correct in principle and unenforceable in practice; pure representations are exported by a layer with no interpreter component, the regular form of the allowlist
    * ONLY_LAYERS <- PRELUDE: a layer names only layers
  * EDGE_PLACE+: each edge has exactly one place in the upper layer, which alone names the lower layer and says what the lower layer's values mean here (from the owner's image, "a gesture at")
    * HIDING? <- FRICTION: how much that place hides of the lower layer's types, and where an alias is wanted; held open by the owner, to be decided on evidence
    * INTERPRET?+ <- HIDING: it hides a lower type exactly where this side relies on an invariant the type doesn't carry (an IOU becomes a Claim or a Debt; an Amount passes through). [Kids' finance][finance] supports it; a lowering with a change event would test it
  * GRADES <- ACYCLIC: what a layer may do with a value follows from how it holds it: carry an unbounded type parameter; a protocol's operations on a bounded one; public operations on an opaque type from below; full inspection of its own closed sum. Inspecting a higher layer's value by its class is the breach, since that names the class
  * ROLE_PER_INVARIANT+: one role per invariant relied on (a parent is three roles at school: may collect, may be called, may see records)
  * REQUESTS!: a layer performs no effect; it emits values of a request type it declares, and the layer above interprets them, purely or as requests of its own
    * ROOT <- REQUESTS ACYCLIC: every layer is the root of the tree below it; only a layer no other names does real effects
    * TEST_ROOT <- REQUESTS: a test is a root that answers requests purely, so each layer's tests run without the layers above
    * NO_EXCEPTION?+ <- REQUESTS: no exception to ACYCLIC needs declaring. Both cases had none; a debugger, or a middlebox that reads several layers, is the untested counterexample
  * NAMESPACE!: layers are named `bkz.strict.X`, with X's effects, if any, in a sister namespace, `bkz.world.X`. Whether the two are separate, or even separable, is left undefined
    * NAMES?: whether `bkz.*`, `bkz.strict.*` and `bkz.world.*` are the best-fitting names; to be revisited once the rest is more settled (the owner's note)
    * REFERENCE+ <- NAMESPACE REQUESTS: what `bkz.world.X` holds is X's reference interpreter: it performs X's requests for real (the term is the owner's suggestion)
      * ROOM!: the policy leaves room for other interpreters: users write their own for their own purposes, and maintainers may ship more than one
      * COMPOSED <- REFERENCE ROOT: X's reference interpreter can be built from those of the lower layers whose requests X passes on, since performing X's requests includes performing theirs. A possibility that follows, and no rule: an interpreter may answer them any other way
    * STRICT_ONLY! <- NAMESPACE REQUESTS: nothing under `bkz.strict` names anything under `bkz.world`; roots and tests are outside both. A layer that interprets requests purely is ordinary strict code, so the rule needs no weakening for interpreters
    * SPELLING?: how each host spells the two namespaces (a Rust crate or module path, a Lean namespace, an npm scope), and whether "bkz" carries over unchanged. Accepted by the owner as open; it needs an answer per host and stays open for some while
    * WORLD_WHERE_TYPED?: whether a world namespace adds more benefit than cost in a host where an effect already shows in the type (Lean's `IO`); to be revisited
  * NESTING!: layers nest; "sub-layer" and "super-layer" are outside the ontology, and "below" is an edge's direction
  * CASES+: how the policy is tested -- ontology: case, change event
    * TWO!: two initial cases, each in a domain a seven-year-old is conversant with: school and home, and kids' finance
    * CHANGE_EVENT+ <- FRICTION: each case gains a change event (the family moves to a country with other coins; pickup moves from a list to an app), since a static case prices strictness's cost and never its benefit
    * THIRD+ <- TWO: a third case, nested address translation, is taken up only if the two cases with change events leave SKIP or HIDING undecided
  * PYTHON+ <- NEUTRAL: the lowering into Python -- ontology: distribution, module, submodule, namespace, stub
    * DIST+ <- RUNTIME_CAN TYPING_CAN: a layer is a distribution (the `pip install` sense): its dependency list is the one existing form in which a layer's edges are declared, and both RUNTIME_CAN and TYPING_CAN take such a declaration as their input. Any other grain needs a new format to declare edges in
      * DEPS <- DIST: a layer's declared dependencies are its edges; only direct ones count, so access through a declared layer to what it declares is not implied
      * EDGE_SUBMODULE <- EDGE_PLACE DIST: an edge's place is a submodule named for the lower layer, so `ls` shows the wiring
      * NEST_LOWER+ <- DIST NESTING: a nested layer is a distribution under its parent's namespace, and a lint holds that only the parent depends on it, since distributions don't nest
    * STDLIB! <- REQUESTS: tentatively, effectful standard-library parts are layers named `stdlib.*`, which conforming layers must use
      * POOL! <- STDLIB: one distribution holding every adapter is rejected: amending one module's details would pass through it
      * PAIR <- POOL NAMESPACE: an effectful standard-library module X is `bkz.strict.stdlib.X`, holding its requests, and `bkz.world.stdlib.X`, performing them; amending X touches those two and nothing else
      * SINGLETON <- PAIR: a standard-library module with no requests has no `bkz.world` side
      * PURE_EACH+ <- POOL: each pure standard-library module is its own distribution; the prelude holds only what every layer wants (`typing`, `dataclasses`, `enum`, `collections.abc`)
      * NO_STDLIB <- ONLY_LAYERS STDLIB: no layer imports a standard-library module directly
    * BUILTINS_CAN: the effectful builtins can be withheld per distribution for the type checker, per module at run time, and both from one definition -- certified([`python-builtins.d/check.sh`][check], Python 3.13.14, basedpyright 1.40.2)
      * BUILTINS+ <- BUILTINS_CAN ONLY_LAYERS: a layer's `__builtins__.pyi` star-imports the prelude's replacements, so calling an effectful builtin is a type error in that layer alone; a check holds that each layer has that one stub
      * BUILTINS_RUNTIME <- BUILTINS_CAN IDEAL_RUNTIME: the runtime package withholds the effectful builtins too
    * STRICT+ <- GOAL: how a Python layer is held to the policy -- ontology: strict, wrapper, runtime package, typing package, gate
      * IDEAL_RUNTIME!: as an ideal, a violation fails quickly at run time too
      * IDEAL_TYPING!: as an ideal, every such failure, and potentially more, is presented by type checking
      * IDEAL_ONE_TOOL!: as an ideal, liked and not strictly required: no linter beyond the type checker
      * NAME_SAYS <- NAMESPACE IDEAL_RUNTIME: in Python a module's dotted name says whether it is strict, which is what the runtime package keys on
      * WRAPPER+ <- STDLIB POOL: `bkz.strict.stdlib.X` is a strict layer with one exception: it may import the standard-library module X. Anything else it gets from the other wrappers, as declared dependencies
        * UNWRAPPED!: the modules that can't be wrapped by going through others stay unrestricted at version zero, and are to be driven to zero over time
      * RUNTIME_CAN: a package can make each violation fail at run time for modules in the namespace only: an undeclared layer, a standard-library or third-party import, an effectful builtin -- certified([`python-strict.d/check.sh`][strict-check], Python 3.13.14)
        * RUNTIME_OPTIONAL <- RUNTIME_CAN: the runtime package only withholds, so a program that passes with it behaves the same without it, and may be deployed without it
      * TYPING_CAN: basedpyright alone, in one run, reports an undeclared layer, a standard-library import and an effectful builtin per layer, while a withheld module's types still reach a strict layer through its wrapper -- certified([`python-strict.d/check.sh`][strict-check], basedpyright 1.40.2)
        * TYPING_PACKAGE+ <- TYPING_CAN DIST: a typing-helpers package generates the checker's config and its gated typeshed from the layers' declared dependencies, so the edges are written once
        * TYPING_GAPS?: what the type checker still misses ([the findings][strict], "Gaps"): a third-party import; a plain report for a withheld module written in Python; a wrapper's own `sys.platform` tests
  * LEAN!: the second language for lowering is Lean 4
  * BLIND_CUT?: when this session cuts the frozen `python/tea` (`e6049de`) blind, and against which state of the policy. `python-rationalize` has landed its own cut from [the prose][policy] as it stood on 2026-12-08, before DIST and STDLIB were said and while REQUESTS was a candidate; the coordinator compares the two

[policy]: policy.md
[brief]: ../.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md
[scorer]: ../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
[finance]: kids-finance.md
[check]: python-builtins.d/check.sh
[strict]: python-strict.md
[strict-check]: python-strict.d/check.sh
