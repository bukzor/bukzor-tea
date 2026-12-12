# A layering policy, apart from any language

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, with
> the owner, in the notation of `Skill(llm-claims)`. A trailing `!` records
> the owner's ruling, sensatim; `+` is the agent's choice, in force unless
> vetoed; `?` is open (`?+` and `?!` while the agent or the owner works from
> an answer); a bare claim follows from what its `<-` names.

The owner rules by editing a sigil in place, or in chat by label. A label not
stated here (RUNTIME_CAN, TYPING_CAN) is stated in [the Python
lowering][python]. The policy is worked against [the case studies][cases]. Which rules bear which
benefit is [a ledger of its own](benefits.md).

## Terms

- **Representation**: what a value is made of (`int`, `str`, bytes).
- **Role**: one meaning of a representation; a type of its own.
- **Layer**: a universe of types: a group of roles and the code over them,
  with one facade. It may contain layers.
- **Facade**: what a layer gives out and promises to keep.
- **Edge**: "may name", from one layer to another.
- **Request**: a value a layer emits in place of performing an effect.
- **Binding**: the layer that holds one non-strict system for strict code.
- **Plainly correct**: code whose correctness a reader can establish by
  reading it, with no argument to construct; and such that no change that
  might break it, to it or to what it relies on, could pass both type checking
  and casual inspection. Where there is doubt, it is not plain.
- **Root**: what interprets a layer's requests; a layer no other names.
- **Interpreter**: X's world side, `bkz.world.X`, which performs X's requests
  for real; a layer, not a strict one.
- **Capability**: an authority in the domain (an entry on the pickup list, a
  phone number), passed as a value, never held by name.
- **Testing**: the tested tools used by tests but not by what ships.

## The claims

* LAYERING+: a layering policy apart from any language -- ontology: layer, edge, role, representation, capability, root, facade, request, binding
  * GOAL!: layers are type universes with restricted access to one another's types, such that reasoning per universe is simplified and a ball of hair can't form across layers, by construction ([the brief][brief], Context)
  * FRICTION!: a rule's friction must buy more than it costs; the test is "what goes wrong under a lower-friction policy?"
  * READS_TRUE!: every line of a layering reads true: a declared edge is one the layer's own code uses, and a name a facade gives out is that layer's to give. A rule that forces a false line is indicted by it (the owner, of a facade that would carry another layer's names: "'reads false' is an indictment against the design that I take seriously")
  * HAIR_WITHIN?!: within a layer too, a ball of hair should not form, eventually; what that takes is unknown. Much of the way there is keeping the world side and the bindings simple, so that essentially all logic is strict (FEW). Between files, a check holds it (MODULE); within one file, what would close it is a statement that a check can hold
  * RULE_BENEFIT!: a rule is not softened at the first sign of cost. We must first examine its benefits ([the benefits](benefits.md)), and then the change is one of: nothing rests on the rule; something does, and it is given up by name; or the same benefits are had another way, more cheaply. A cost shows at once and a benefit is diffuse, so without this every softening looks reasonable
  * TENTATIVE!: where one fork of an open question is easier to move away from than the other, that fork is asserted tentatively (`?!`), pending plenty of evidence
  * CHEAP!: small layers should be cheap; as an ideal, an empty layer costs nothing. How that pays out is inherently a question per host
  * NEUTRAL!: the policy is a spec apart from any language, lowered to Rust, Lean 4, TypeScript, Python and more
  * LISTED!: a consequence is listed where its derivation takes work a reader is unlikely to do readily
  * PLURAL!: a plural name is reserved for a collection of what is already named in the singular, in every kind of name alike. So a layer's tests are its `[tests]` group, each member a test
  * ACYCLIC <- GOAL: edges ("may name") between layers form no cycle. Two layers that name each other can't be reasoned about one at a time
    * KNOT <- ACYCLIC: a higher layer may define recursion among lower layers' types as members (`X = Sequence[X] | B.a | B.c`). A lower type needs a parameter only where it must itself contain the recursion, since it can't name the higher type
    * MERGE <- ACYCLIC: types that must name each other sit in one layer
    * PEERS <- ACYCLIC ROOT: peers that exchange values without naming each other meet through a layer both name, and a root wires them (a child and a parent, through `iou` and `money`)
    * SPAN <- INSIDE GROUP_FACADE: a public interface that spans layers is a facade of a layer that holds them; its users name only it, and it adds no edge among the layers it holds
    * WITHIN+ <- GOAL AUTHORITY: the policy restricts between layers, never within one; the goal speaks only of access between universes, and restricting inside one is declined. Two parties that must be told apart are two layers, or one holds a capability the other lacks (a child forging a parent's note is inside the household)
    * SIZE+ <- MERGE: the policy puts no pressure on a layer's size or a graph's density; one fat layer and a flat dense graph are both legal, and [the scorer][scorer] is what weighs them
    * SKIP! <- READS_TRUE: every edge is declared, and a declared edge may skip a layer that another path reaches; nothing is reached without a declaration. Forbidding the skip would have the layer between give out names that are not its own
      * SKIP_TO_OWNER <- SKIP OWN_TYPES: a layer that names a type the layer between passes on declares the type's own layer, since that is the only place the name is
    * TEST_LAYER!: a layer's tests form a strict layer of their own, at least conceptually: tests invariably need what the system under test does not. A host may define a strict layer by the mechanism it conventionally uses for test dependencies
      * TESTING!: a layer's testing is a layer too: the tested tools used by tests and not by what ships
        * TESTS_PLAIN!: tests MUST be plainly correct. A branch or a loop is allowed where it is plainly correct. Which a given piece is, is the judgement of whoever writes the test
        * TESTS_CHECKED <- TEST_LAYER CHECKER_REPORTS TESTS_PLAIN: tests are type checked, as any strict layer is, and how much of a test can be plain depends on it. Where tests go unchecked, as in many Python shops, only casual inspection stands in a breaking change's way, so less is plain and more moves to testing
        * MOVE_OR_MAKE_PLAIN! <- TESTS_PLAIN TESTING CAN_FAIL: code for a test that is not plainly correct SHOULD move to testing, or be replaced by code that is; either meets it. The bar is very low: code that looks innocent can hold the worst bug. Its test is owed after the move, and is no condition of it
        * CAN_FAIL!: a test is correct only if it can fail: some fault in what it tests would fail it. This is a fundament of reasoning about test code: most people agree when it is put to them, and few decide by it. The worst bug in a test is one that quietly makes it impossible to fail, and it changes no result
        * TESTING_TESTED <- MOVE_OR_MAKE_PLAIN CAN_FAIL CONFORMANCE: testing with no test of its own is reported, as a debt and not a failure of the move. A tool's test shows that it can fail
        * NOT_SHIPPED <- TESTING TEST_ROOT EDGE_USED CONFORMANCE: nothing that ships declares testing, and nothing declares a tests group
      * TEST_INHERITS+ <- TEST_LAYER FRICTION: a test layer sees what its layer sees, and declares only what it needs beside, as the hosts' mechanisms for test dependencies already have it. Repeating the layer's list bought nothing in [kids' finance][finance]
      * WORLD_TESTS+ <- TEST_LAYER REQUESTS STRICT_ONLY: a test that performs an effect, or that tests world-side code, is world-side itself (in `python/tea`, the host's tests, and four that run the type checker)
      * REIFY?! <- CHEAP TENTATIVE: a test layer, and a layer's testing, is a named group within the tested layer, tentatively; a unit of its own is the same idea taken all the way, and moving to one is mechanical once the group's edges are declared apart. A group that outgrows its unit would close it
    * TEST_EDGE <- TEST_LAYER READS_TRUE: an edge that only a layer's tests use is the test layer's, declared apart from the layer's own (Python's dependency groups, Cargo's dev-dependencies). Merged, it makes a peer look like a layer between ([the Python's first cut][probe]: `host: record` is the host's tests')
  * PRELUDE! <- ACYCLIC: a prelude every layer may name freely is correct in principle and unenforceable in practice; pure representations are exported by a layer with no interpreter component, the regular form of the allowlist
    * ONLY_LAYERS <- PRELUDE BINDINGS: a layer names only layers; a binding names one thing more, the system it binds (BINDINGS)
  * STRICTIFY!: a non-strict system SHOULD get a single-purpose layer to hold it, its binding: the one place that names it and says what its values mean in strict terms. Between strict layers the declaration is the edge, and no layer keeps a module per edge
    * BINDINGS! <- STRICTIFY READS_TRUE: a binding lives in a namespace of its own, where the last part of its name is the system it binds, as the host imports it. It binds and does not make nice: it is that system's face to strict code, so the system's names are its to give (READS_TRUE), and no other layer's. Making nice is for a strict layer above it
      * BINDINGS_NAME+ <- NAMESPACE BINDINGS: the namespace is `bkz.bindings.X`, a sibling of `bkz.strict` and `bkz.world`. A sibling claims no inheritance, where a subtree of `bkz.strict` would read as its rules and more; and the name is the longest of the three, so the most-used is the shortest
      * MAY_NAME+ <- BINDINGS ONLY_LAYERS STRICT_ONLY: a binding may name its system and other bindings; a strict layer may name strict layers and bindings; the world side may name anything. A binding that named a strict layer could grow nice by leaning on it
      * FEW!: modules under `bkz.bindings` and `bkz.world` are kept few; they are the code no checker fully holds, so each is one a person must read. CHEAP is for strict layers
      * BINDING_REQUESTS <- BINDINGS REQUESTS REFERENCE: a binding performs nothing: what its system does becomes requests, and `bkz.world.X` performs them. A foreign system that only the world side reaches needs no binding (a school's phone)
    * STRICTIFY_MUST?! <- STRICTIFY TENTATIVE CHEAP: tentatively that SHOULD is a MUST, in both parts below: a ban is easier to lift than to impose. Plenty of evidence would close it, such as the first ten strictifying layers written; the cheaper a layer, the less the ban costs
      * STRICTIFY_ONLY?! <- BINDINGS: a layer that strictifies a non-strict system adds nothing to its semantics and changes nothing of them. Against it would be a strictifying layer that can't be written so; and no checker can tell the two apart, so this one is held by review, of `bkz.bindings` alone
      * STRICTIFY_ONE?! <- BINDINGS: a binding binds one thing, the system its name ends in (so `os` and `os.path` are one), and a system has one binding; the namespace has no way to say otherwise. Against it would be a binding that honestly wants two systems
  * OWN_NAMES? <- OWN_TYPES ALIAS: whether an alias for a role stands under OWN_TYPES: the store's `Price` is `money`'s Amount, on purpose. [The account][within] answers that a role is a type of its own (Terms), so the store may give out its `Price`, and an alias that only renames another layer's role is a re-export. A span's re-exports are no question: their types are made inside the layer (OWN_INSIDE)
  * OWN_TYPES! <- READS_TRUE BINDINGS: outside the bindings, a layer has no types to give but its own, in the manner of Rust's orphan rule: the names in its namespace are of types it made, and to re-export another layer's type it needs at minimum a newtype. A binding gives its system's (BINDINGS). So every type has one name and one home
    * PASS_ON <- OWN_TYPES SKIP: a layer's signatures may mention a type of a layer it declares, under that layer's name; that passes the type on and re-exports nothing
  * PROMISE!: a facade says what a layer promises, and is no limit on what a layer above can reach. Those who write a layer predict poorly what its users will need, so deviating from it should cost in proportion to the deviation, and never a fork or a wait
    * REACH_IN?! <- PROMISE TENTATIVE: a layer may use what another does not promise, with hygiene that makes it as if it had forked that layer. It is declared, as a marked edge. It is pinned to the exact version it reached into, and an upgrade is its own to redo. It is confined to one single-purpose layer whose facade gives only types of its own, so that a value made past the other's facade never leaves as the other's type. A live need would test it; none is built before one
      * // the owner leans against a namespace for such layers
      * // in strict code this is most of the way free: nothing there can amend another module's objects. Where a host gives no access (Rust), the same is had by patching the dependency
    * OVERRIDE <- PROMISE ROOM BINDINGS FEW: the code under `bkz.bindings` and `bkz.world` is small and simple, so it is cheap to fork or override: an interpreter is anyone's to write, and a binding is replaced whole, at the root
  * HIDING? <- FRICTION: when a layer hides a lower layer's type behind an opaque one of its own, and where an alias is wanted. No rule picks for every edge: a type passed on is a real dependency, and hiding it moves the cost of a change below to this one layer and charges for that at once, so it pays by how likely the change is and how many layers hold the type
    * PASS_OR_WRAP <- OWN_TYPES PASS_ON: two choices survive for a lower type: pass it on, or give an opaque type of this layer's own. A transparent newtype or an alias costs like the second and contains like the first
    * EXPOSED? <- PASS_ON: whether a layer marks the edges whose types it passes on, so that passing one on by accident fails a check, and the layers a later wrap would touch can be listed. Lean's `public import` is such a mark. Left by the owner to when it is needed
    * INTERPRET?+ <- HIDING ROLE_PER_INVARIANT: a layer hides a lower type exactly where this side relies on an invariant the type doesn't carry (an IOU becomes a Claim or a Debt; an Amount passes on). Three change events support it. In [kids' finance][finance], run in code, a change to the Amount's representation and then one to its operations each cost the same to mend whether the layers between passed it on or wrapped it; the wrapping had cost 45 lines and contained nothing, while the Claim cost one function and was left alone. At [school][school], on paper, the school relies on facts the pickup vendor's record lacks, and wrapping it keeps the families untouched at every change of vendor. A case where a layer above holds a wrapper's type and never the wrapped one is untested
    * EXIT <- PASS_ON SKIP: an opaque type that offers a way back to the lower type passes it on again, so it contains a change only for holders that never take the exit; a layer that declares the lower layer for its own use will take it (in kids' finance, every one did)
    * ALIAS?+ <- HIDING ROLE_PER_INVARIANT: an alias only where one type holds several roles on one side (a price, a payment and change are all amounts at the store). It serves a reader and a checker sees through it, so the scorer of what a reader must resolve is its evidence
    * HIDING_SPLIT <- ROLE_PER_INVARIANT NEUTRAL CHEAP FRICTION: whether a boundary is a role is apart from any language, and so is the benefit, since the failures are the domain's; the cost of a distinct type is per host, so one role may lower to a distinct type in one host and an alias in another
  * GRADES <- ACYCLIC: what a layer may do with a value follows from how it holds it: carry an unbounded type parameter; a protocol's operations on a bounded one; public operations on an opaque type from below; full inspection of its own closed sum. Inspecting a higher layer's value by its class is the breach, since that names the class
    * HANDED_IN+ <- GRADES AUTHORITY: a class handed in as a value is a capability, and testing a carried value against it names nothing, so it is no breach (`Each(Tick)` in `python/tea`). [The probe][probe] priced the alternatives: each moves the same test up a layer, rewrites every trace, and gains no benefit
    * REFLECTION? <- GRADES: whether what every value supports (equality, hashing, a dataclass's fields, encoding) is a protocol's operation or inspection by representation; `python/tea`'s keys and its wire rest on the answer
  * ROLE_PER_INVARIANT+: one role per invariant relied on (a parent is three roles at school: may collect, may be called, may see records)
    * BETWEEN_VALUES <- ROLE_PER_INVARIANT: an invariant between values (payment is at least price) is no role's; it is a check at run time, except in a dependently typed host
  * AUTHORITY+: authority is a value handed in, never a name ("your mom sent me" is the breach; schools write the policy down)
  * REQUESTS!: a layer performs no effect; it emits values of a request type it declares, and the layer above interprets them, purely or as requests of its own
    * ROOT <- REQUESTS ACYCLIC: every layer is the root of the tree below it; only a layer no other names does real effects
    * TEST_ROOT <- REQUESTS TEST_LAYER: a test layer is a root that answers the tested layer's requests purely, so it is strict itself
    * NO_EXCEPTION?+ <- REQUESTS ACYCLIC: no exception to ACYCLIC needs declaring. The two small cases had none, and `python/tea`'s monitor reads other layers' machines from above, by its imports. A middlebox that reads several layers is untested
    * FIRST_EFFECT <- REQUESTS ROOT: a layer's first effect changes every layer that calls it, up to the root, since each must pass the request on or interpret it ([school][school], where the pickup list gains one). What it buys there: an outage has an owner, and a practice dismissal releases no child
    * OBSERVATION? <- REQUESTS: whether a write that no result depends on is an effect: a log. `python/tea`'s monitors need not wait on the answer: a monitor can be a marker where a program is composed, and whoever makes the run reads the markers into machines that record, their sinks the root's ([measured][monitor]: the same records, and every trace unchanged). Until DATA_READ_TWICE is built, a monitor writes to the sink a ContextVar names, which stands only if the answer is "no effect"
    * REINTERPRET+ <- REQUESTS ROOT: a root may read a layer's values another way, as well as interpret its requests: a marker that is a no-op where it is composed is a machine where the run is made (the owner's "lasagna"). It needs the layer's values to be data the root can walk
      * DATA_READ_TWICE! (todo): a decorator is just data, then used more than one way as needed, as Lisp's code is. For `python/tea`'s monitors the plan of record is the strict form: the markers read into a strict machine whose output at each step is the run's outputs and the records made, which the root writes ([A′][monitor]). When it is worth doing is a separate question. Pyramid's `venusian` holds the same ideal (a decorator only records; a later scan acts) and may have ideas to take
    * CALLABLE? <- AUTHORITY REQUESTS: whether a callable that performs, handed into strict code as a value, is an authority (AUTHORITY) or an effect (REQUESTS)
    * MEMO? <- REQUESTS: whether a cache that outlives a call and changes no result is an effect
  * NAMESPACE!: layers are named `bkz.strict.X`, with X's effects, if any, in a sister namespace, `bkz.world.X`. Whether the two are separate, or even separable, is left undefined
    * NAMES? <- NAMESPACE BINDINGS_NAME: whether `bkz.*`, `bkz.strict.*`, `bkz.bindings.*` and `bkz.world.*` are the best-fitting names; to be revisited once the rest is more settled (the owner's note). Owed then (todo): the ledgers and pages say "interpreter" for "world side", and "layer" alone for "strict layer" (WORLD_SIDE)
    * REFERENCE+ <- NAMESPACE REQUESTS: what `bkz.world.X` holds is X's reference interpreter: it performs X's requests for real (the term is the owner's suggestion)
      * ROOM!: the policy leaves room for other interpreters: users write their own for their own purposes, and maintainers may ship more than one
      * COMPOSED <- REFERENCE ROOT: X's reference interpreter can be built from those of the lower layers whose requests X passes on, since performing X's requests includes performing theirs. A possibility that follows, and no rule: an interpreter may answer them any other way
    * STRICT_ONLY! <- NAMESPACE REQUESTS: nothing under `bkz.strict` names anything under `bkz.world`; a root that performs effects is outside both. A layer that interprets requests purely is ordinary strict code, so the rule needs no weakening for interpreters
    * SPELLING? <- NAMESPACE NEUTRAL: how each host spells the two namespaces (a Rust crate or module path, a Lean namespace, an npm scope), and whether "bkz" carries over unchanged. Accepted by the owner as open; it needs an answer per host and stays open for some while
    * WORLD_WHERE_TYPED?! <- NAMESPACE TENTATIVE: the world namespace is kept in every host, tentatively, also where an effect already shows in the type (Lean's `IO`): merging two namespaces later is mechanical, and splitting one is not. A lowering into Lean that shows the cost would close it
    * WORLD_SIDE! <- REFERENCE COMPOSED ONLY_LAYERS MAY_NAME ROOT: X's world side, `bkz.world.X`, is X's **interpreter**: a layer, and not a strict layer. So the listing has three kinds, layers, bindings and interpreters, and "layer" alone can mean a strict one. [The probe][probe]'s listing gives it a line, and one world side may be built from another's (COMPOSED); but a layer names only layers (ONLY_LAYERS) where the world side may name anything (MAY_NAME), and only a layer no other names does real effects (ROOT), where a world side performs requests for real and is named by its root (REFERENCE). The answer says how far ACYCLIC, TEST_LAYER and the benefits reach the world side
  * NESTING!: layers nest; "sub-layer" and "super-layer" are outside the ontology, and "below" is an edge's direction
    * INSIDE! <- NESTING PROMISE: a layer's inside is the layers it holds, hidden from everything outside it, at every depth: an inner layer is reached from outside its holder only through the holder's facades, and its own inside is hidden from its siblings. Every rule holds inside as anywhere; what is cheaper inside is a change, since an inner facade is amended with its callers ([the account][within])
    * OWN_INSIDE! <- INSIDE OWN_TYPES: a type made anywhere inside a layer is that layer's own, so its facades may give it out. A type made outside the layer still needs a newtype (OWN_TYPES)
    * GROUP_FACADE! <- INSIDE REIFY ROOM: a layer holds named groups, each a layer with its own edges, and gives one facade per kind of reader. `X.G` holds the public interface of `X`'s group `G`; a group nobody declares, such as its tests, has none. In `python/tea`: `tea.py` for writing a program, one facade for running one (from `host`, and `Running`, since every host runs one) and one for testing one (`replay`); so `host`, the world side, is inside `tea` too
    * MODULE! <- INSIDE HAIR_WITHIN: a file (in Python, a plain module) is the host's unit of text, never a layer. Within a layer the files import without a cycle, which a check holds; that is the first hold on a ball of hair within a layer. Within one file nothing holds it, and that is SIZE's and the scorer's. A layer is a declared group of files with its facade ([the account][within])
    * ONE_NAME <- INSIDE OWN_INSIDE: from outside a layer, each type it gives out has one name, the one its facade gives; inside, its home layer's. So a type moved inside a layer breaks no reader outside (RECUT). `traces_test.py`'s `tea.core.core.Machine` is the breach that shows it
  * CASES+: how the policy is tested -- ontology: case, change event
    * TWO!: two initial cases, each in a domain a seven-year-old is conversant with: school and home, and kids' finance
    * CHANGE_EVENT+ <- FRICTION: each case gains a change event (the family moves to a country with other coins; pickup moves from a list to an app), since a static case prices strictness's cost and never its benefit
    * FOREIGN_IN_CASES! <- TWO STRICTIFY REQUESTS: each of the two cases holds a foreign system and an effect. The bank is somebody else's, so it is a binding, and opening an account is a request. School's change event brings one in: the pickup app is a foreign system, so the event replaces a layer of ours by a binding
    * LOWERED! <- TWO PASS_OR_WRAP: kids' finance is lowered into Python and its change event run there, so that a layer costs something and passing a type on is priced against wrapping it (PASS_OR_WRAP)
    * THIRD! <- PROBE: the third case is `python/tea`, which is real: it has effects, tests, testing, and a monitor that reads other layers from above. PROBE is its study
  * PLATFORM?! <- REQUESTS STRICTIFY ONLY_LAYERS: tentatively, the platform's own effectful library is layered too, and conforming layers must use those layers
    * TOGETHER! <- PLATFORM: what changes together ships together: one unit holding every layer's interpreter is rejected, since amending one layer's details would pass through it
  * LOWERING+ <- NEUTRAL: what any host's lowering must meet -- ontology: host, lowering, checker
    * BUILD_FAILS!: as an ideal, a violation fails quickly when the code is built or run
    * CHECKER_REPORTS!: as an ideal, every such failure, and potentially more, is presented by the host's own checker
    * ONE_TOOL!: as an ideal, liked and not strictly required: no tool beyond that checker
    * CONFORMANCE!: what type checking can't report is checked by a second tool, something like a packager's conformance-test helper
      * EDGE_USED! <- READS_TRUE CONFORMANCE: an edge that a layer declares and its own code never uses is reported; no type checker could report it
      * OWN_TYPES_CHECK <- OWN_TYPES CONFORMANCE: the same helper reports a layer whose namespace holds another layer's name
    * DECLARED_ONCE+ <- CHECKER_REPORTS ONE_TOOL TEST_LAYER: a layer is declared where the host declares dependencies: a unit's own list (a distribution's, a crate's, a package's) or one of its named groups, so one unit may hold a layer and its test layer. Its edges are written once, there, and every enforcement reads that declaration
    * PYTHON_CAN <- RUNTIME_CAN TYPING_CAN: Python, the weakest of the four hosts at this, meets all three but for the gaps its claims list, so no rule here need be weakened for a host's sake ([the Python lowering][python])
    * LEAN!: the second language for lowering is Lean 4
    * LEAN_CAN: under Lean's module system an import is private to the importer unless written `public import`, so a layer names only what it imports and a re-export is explicit; with plain imports, whatever an imported module imports is visible too -- certified([`hosts.d/check.sh`][hosts], Lean 4 v4.36.0)
    * TYPESCRIPT_CAN: `tsc` alone reports an undeclared package (given pnpm's layout, where only declared dependencies are linked), the platform's library (`types: []`) and its globals (`lib` without `dom`) -- certified([`hosts.d/check.sh`][hosts], TypeScript 6.0.3, pnpm 12.26.0)
    * HOSTS <- PYTHON_CAN LEAN_CAN TYPESCRIPT_CAN: in three hosts a layer sees only what it declares directly, so that transitive relations are explicit costs no extra mechanism; Rust is unprobed
    * ROLE_LOWERING?+ <- HIDING_SPLIT: how a role and a facade lower in each host, on paper and unprobed ([the table][roles])
  * LISTING+ <- DECLARED_ONCE PLURAL: a checker reads the layers' declarations and prints the layering, one line per layer, for other tools to read ([the format][listing]). A group of a layer's unit is written `layer[tests]`, and `layer[testing]` for its testing
  * PROBE!: the sprint's probe applies the policy as it is now ruled to `python/tea`, and argues each difference from the Python's own cut by the claim that forces it. That cut was made by hand from this policy's prose as it stood at `a4cca78`; what the policy did not answer for that tree is [its record][first-cut], Decisions and Open Questions

## Declaring a layering

A layering is declared in each layer's own list of dependencies
(DECLARED_ONCE). The listing a checker prints from them has one line per
layer: its path, a colon, the layers it may name.

```
household: school
school: school/classroom school/nurse
school/classroom: school/nurse
school/nurse:
```

## Roles and facades, per host

On paper; no row is probed.

| | Python | TypeScript | Rust | Lean 4 |
| --- | --- | --- | --- | --- |
| Role, transparent | `type Fd = int` | `type Fd = number` | `type Fd = i32` | `abbrev` |
| Role, distinct | `NewType` | a branded type | `struct Fd(i32)` | `structure` |
| Facade | `_private`, a lint | `exports` | `pub(crate)`, the compiler | `private`, the compiler |

What a distinct type costs: a Python `NewType` loses its role under
arithmetic; a Rust newtype forwards its operations by hand; a TypeScript brand
needs a cast; a Lean `structure` needs projections. Lean's `def` sits between
the two role rows: unfolded by unification, not by instance search.

[listing]: #declaring-a-layering
[roles]: #roles-and-facades-per-host
[hosts]: hosts.d/check.sh
[first-cut]: ../python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md
[probe]: python-tea.md
[cases]: case-studies.md
[brief]: ../.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md
[scorer]: ../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
[finance]: kids-finance.md
[school]: school-and-home.md
[monitor]: monitor.md
[python]: python-claims.md
[within]: layers-within-layers.md
