# The scorer's design, as claims

The design of `measure/`, as a claim ledger (`Skill(llm-claims)`). Where it and
the prose of `README.md` differ, the claims govern. What a Lean model of it holds
open and proves is a second ledger, `formalization.md`.

> [!DRAFT] agent-authored 2026-12-09 by the session `design-scorer`, vetoable:
> every claim signed `+`, and every bare one's derivation. A `!` records the
> owner's ruling, quoted where the words are theirs; the dates are when they
> said it.

> [!DRAFT] agent-authored 2026-12-09 by the session `design-scorer-lean`,
> which wrote `formalization.md`, vetoable: PARAM_SETS's partition, and CHOICE_REF,
> ERROR_CLASS, INTERFACE_COST, SPLIT_SCOPE, MERGE_SIGNATURE and MOVE_GAPS.
> By `design-scorer`, 2026-12-09, vetoable: the answers proposed beside them
> (SPLIT_THRESHOLD, SIGNATURE_BY_USE, MOVE_ENTANGLED, CHOICE_CLASSES,
> ERROR_NOT_CLASS, INTERFACE_ONE), and INFERENCE_BOUNDED restated; and, to
> its findings at 69e641e, SPLIT_CUT, SHARE_NOTHING, CONCERN_WHOLE and
> WRITES_PER_ATTRIBUTE, with POLY_SCORES and UNITS_ONE restated.

* SCORER+: a package's score is what a reader must resolve to understand it, summed over its parts; lower is simpler -- ontology: part, score, reader
  * SIMPLER_NOT_SMALLER!: "More, simpler parts is often overall simpler. Especially since it makes extraneous/optional parts easier to remove/optionalize" (2026-12-07)
  * STRAWMAN!: the score is "a sum of a measure f(input entropy, output entropy) across all components" (2026-12-07)
  * PROPERTIES+ <- SIMPLER_NOT_SMALLER!: any approximation keeps three properties, since they are why the criterion was chosen (the brief's, by `gmvc-layers`, 2026-12-07)
    * SPLIT_LOWERS+: splitting a part across a cut that little crosses lowers the score
    * MERGE_KEEPS+: merging two parts that share nothing never lowers it
    * MOVE_KEEPS+: moving a concern whole from one part to another leaves it unchanged
    * SPLIT_CUT+: SPLIT_LOWERS's "a cut that little crosses" is measured by the data crossing the cut, counted
    * SHARE_NOTHING+ <- SIMPLER_NOT_SMALLER!: MERGE_KEEPS's "share nothing" is no datum in common. Two parts that name one definition, both calling `log`, share nothing: each is still removable alone, the owner's reason for more parts. So PER_COMPONENT is derived, and MERGE_SIGNATURE is a failure until SIGNATURE_BY_USE (`formalization.md`, PREMISE_HINGES)
    * CONCERN_WHOLE+: MOVE_KEEPS's "a concern whole" lands as a component of its own; one landing inside a component is entangled (MOVE_ENTANGLED)
    * SPLIT_SCOPE? <- SPLIT_ARITH SIMPLER_NOT_SMALLER!: whether SPLIT_LOWERS holds of every split, or only past SPLIT_ARITH's threshold. COMPOSITE raises a 2 × 2 split from 4 to 7, and the owner's "often" allows either reading; the owner's answer closes it
    * SPLIT_THRESHOLD+ <- SPLIT_ARITH SIMPLER_NOT_SMALLER!: SPLIT_SCOPE's answer, proposed: SPLIT_LOWERS holds past SPLIT_ARITH's threshold. The owner's "often" admits splits that do not pay, and a 2 × 2 split whose composer calls both halves adds a part and two names for no saving (`regression/split-2x2`)
  * PART+: a part is a function or method. A class is the sum of its methods; a nested function or lambda belongs to the part that encloses it; module-level code is no part yet
  * TEST_BY_NAME+: test code is no part, judged by name only: a module or package named `*_test`, `test_*`, `conftest`, `fixtures` or `testing` (at the coordinator's direction, 2026-12-07)
    * TESTING_NAMESPACE!: test code "also should include all submodules of a `testing` namespace" (2026-12-07)
    * NOT_BY_IMPORTS!: of judging test code by what a module imports: "This is bad: dwim, failsoft" (2026-12-07)
  * CHECKER!: "i'd want to use pyright for the core"; "Why would we not be in typescript at that point?" (2026-12-07)
    * BASEDPYRIGHT+ <- CHECKER!: the whole scorer is TypeScript, in-process on basedpyright's evaluator, pinned; the recommendation accepted with the rest ("i accept all recommendations tentatively, hereafter", 2026-12-08)
  * COMPONENTS+ <- STRAWMAN!: a part's body is scored per component, as the cases each tells apart -- ontology: component, path, exit
    * COMPONENT+: a component is the statements of a body that share no data: a local, a parameter, an attribute of `self` or an output joins two statements, and an earlier exit governs all that follows it
    * PATHS+: a component scores its paths, counted acyclically, each weighed 1 + the attributes of `self` it assigns
      * WRITES_PER_ATTRIBUTE+ (todo): a path's weight counts each attribute of `self` it assigns once: what a path gives is the state it leaves, and two assignments to `self.x` on one path leave one `x`. `columns.ts` counts each assignment, a defect. Checked: the properties and REGROUP hold per attribute (`formalization.md`, WRITES_COUNTED, 7cf68f0)
      * PATH_RULES+: how paths combine:
        * branches in sequence that both continue multiply; an exit adds the paths that reach it; arms add
        * a loop is its body's cases; a comprehension counts as the loop it abbreviates
        * a `finally` runs after every path of its `try`; a `break` skips the loop's `else`
        * `assert c` is `if not c: raise`; `and`/`or` and a conditional expression are the conditionals they abbreviate
        * a `match` case is reached on the paths where its guard holds; a case is irrefutable by the parser's `isIrrefutable`
      * REACH+ <- CHECKER!: a statement the checker finds never completing exits; a `raise` an enclosing handler catches leads into the handler
  * NAMES+ <- PART+: a part pays for the package's definitions it names -- ontology: name, signature
    * DIRECT+ <- MOVE_KEEPS+: a part pays for what it names directly. A reader of `a` who meets a call to `b` resolves `b`'s interface, and `b`'s body is `b`'s own cost. Counted transitively, a concern moved into a part with more callers is charged once per caller, so a move changes the score; a split still gains, past a threshold that grows with the callers (3 × 4 from 2 callers) (`formalization.md`, DIRECT_BY_MOVE, 63cc1f6)
    * NAME_BY_CHECKER+ <- CHECKER!: a name lands where the checker declares it: through imports, re-exports and types; in code the checker judges unreachable, by scope
    * SUBCLASS_REASSIGN!: a subclass's reassignment of an attribute names the base class's declaration (2026-12-07)
    * PER_COMPONENT+ <- MERGE_KEEPS+ MOVE_KEEPS+ COMPONENT+: a name counts once for the signature, and once more for each component that names it and the signature does not. Counted once per part, two parts that both call `log` cost one name less merged
  * COMPOSITE+ <- PATHS+ NAMES+: a part's score is the sum over its components of paths and their writes of `self`, plus its names; a package's is the sum over its parts
    * SPLIT_ARITH <- COMPOSITE+: a product of k factors, every branch but the last continuing, gains from a split whose composer calls its parts only where it exceeds their sum by more than k + 1: from 3 × 4, or 3 × 3 × 3. 3 × 3 breaks even (9 against 3 + 3 + 1 + 2), as `properties/split-natural-3x3` shows. The threshold moves: an early exit stops the product and costs the composer a path per part but the last that may exit (3 × 4 returning early on 2 of 3 is 6 against a split's 11); writes make a split gain sooner (2 × 3 assigning `self.x` on every arm of its second gains, 12 against 11); names two parts' signatures share, and data crossing the cut, make it gain later (`formalization.md`, 7cf68f0: SPLIT_EXITS, SPLIT_WRITES, SPLIT_SIGNATURES)
  * EVIDENCE+ <- PROPERTIES+: what keeps a change to the scorer -- ontology: labelled pair, example, agreement, judge, tie
    * KEPT_IF+: a change to the scorer is kept if `calibrate` does not fall, the properties hold, and the examples' agreement does not fall
    * CALIBRATE: `score` ranks 5 of 5 labelled pairs; pair 022 by one point (261 against 260) -- certified(`pnpm -s scorer calibrate`, at 065422d)
      * PAIR_022?!: whether 022's after is simpler, or only right for the formalism ("the right thing for the formalism"); the owner's answer closes it
    * MOVES!: each move of a change of presentation (fold, cut, lift or lower, generalize, restrict, re-represent, drop or defer) is "a 'simplification'", and "it would be excellent if our scorer would/could make them quantitative" (2026-12-08)
    * MOVES_EXAMPLES! <- MOVES!: "one or more examples per-move that, to a knowledgeable reader, looks 'obviously better/simpler' after the move / and perhaps some counterexamples of badly-applied moves / then we work toward getting our measure to agree on them" (2026-12-08)
    * TIES+ <- MOVES_EXAMPLES!: beside them, pairs a reader calls equal (a renaming, a reordering, an equivalent idiom), which the scorer must score equal, so that it is not fitted to one-sided labels (the first judge's finding)
    * BLIND_JUDGE+ <- MOVES_EXAMPLES!: a judge on `fable` labels each pair blind before reading its label ("ask boss for a fable subagent to judge", 2026-12-08); a label is kept only where its argument survives the blind verdict
    * JUDGED_ONCE: 22 of 23 blind verdicts matched the labels; 21 kept, one fixed, one relabelled, where the scorer was right -- certified(`measure/.claude/moves.kb/2026-12-08-002-judge.md`, a535e0f)
    * JUDGED_TWICE <- BLIND_JUDGE+ TIES+: the eight pairs new or changed since keep their labels, all eight blind verdicts matching, two by argument; `equal/reordered` is the weakest tie -- certified(`measure/.claude/moves.kb/2026-12-09-005-judge-again.md`, 084c6cd)
    * AGREEMENT: 24 of 26 pairs agree, and the 3 ties score equal -- certified(`pnpm run check`, at dd11db9)
    * MISS_STRIP: `lift-or-lower/lift-bad-stripping` scores 10 = 10: a rule restated in each reader as straight-line code (`str.strip` in a comprehension) tells nothing apart and names nothing of the package -- certified(`pnpm run check`, its todo, at dd11db9)
    * MISS_TUPLE: `re-represent/bad-config-as-tuple` scores 22 against 13, the wrong way: each field read was a name, and an index names nothing -- certified(`pnpm run check`, its todo, at dd11db9)
    * REAL_043: the pump's cut along purity scores 299 against 297, rightly by 2 -- certified(`compare 82c2b79~1:python/tea 2753cec:python/tea`, the scorer at 065422d)
    * REAL_066: places as indexes score 431 against 462, wrongly: `First`, `Second`, `Anywhere` and eight type parameters went, and types cost nothing -- certified(`compare 8532f9b:python/tea 30b92c6:python/tea`, the scorer at 065422d)
    * MERGE_SIGNATURE?+ <- MERGE_KEEPS+ PER_COMPONENT+: merging two parts whose signatures name the same definition of the package lowers the score by 1, since the signature's names are one set (`src/columns.ts`, `names`). `properties/merge-shared-name` names `log` in bodies alone; an example of a shared signature name closes it
    * MOVE_GAPS?+ <- MOVE_KEEPS+ COMPONENT+ PER_COMPONENT+: moving a concern changes the score where it lands inside a component, whose paths then multiply with it, or in a part whose signature names what it names, which it then stops paying for. `properties/move-into-a-namer` meets neither; an example of each closes it
    * SIGNATURE_BY_USE+ (todo) <- MERGE_KEEPS+ MOVE_KEEPS+ COMPONENT+: the answer to MERGE_SIGNATURE and MOVE_GAPS's second case: a signature's names belong to the components that use them: a parameter's annotation to each component reading the parameter, the return annotation to each that returns. A parameter no component reads counts its annotation on its own, as a component of its own in all but paths; decorators and type parameters to each component, since they apply to the whole part: charged to the part once, two parts each decorated `@traced` would pay `traced` once merged (`formalization.md`, REST_EACH, 63cc1f6). Charged to the part once, two parts each with an unread `cfg: Config` would pay `Config` once merged (`formalization.md`, REST_EACH). Then a merge or a move keeps each component's names, the signature's included
    * MOVE_ENTANGLED+ <- MOVE_KEEPS+ COMPONENT+: a concern landing inside a component, its paths multiplying with the host's, was not moved whole: it was entangled, and the move is a split (`README.md`, "The model"). MOVE_GAPS's first case is outside MOVE_KEEPS's premise
  * WIDTHS+ <- STRAWMAN! ENTROPY_ASK! NAMES+ COMPONENTS+: a part pays, for what it names, the entropy in bits of what its use of each interface chooses, beside the 1 for choosing the interface -- ontology: width, unit, interface, choice, contract, told apart
    * ENTROPY_ASK!: of a flag every caller of a lowered store must pass: "wouldn't a simple entropy accounting of arguments catch this?" (2026-12-09)
    * WIDTH_TABLE+: a type's width is the entropy of the maximum-entropy distribution over its values:
      * a type parameter, `None`: 0
      * `bool`: 1; a `Literal` or enum of k: log2 k; `float`: 64
      * a product (fields, tuple, parameters): the sum; a union: log2 of the sum of 2^width over its members
      * `object`: the cap, the largest width in the package
    * RENORM_ASK!: "str has no finite entropy -- can we figure out some kind of measure that accounts for long strings being exeedingly rare, infinite-length strings likelihood zero? But, yes, in general freeform strings should be counted as quite bad entropy. But infinite is unuseful since it doesn't let things be comparable. We need some manner of renormalization..." (2026-12-09)
    * UNITS_HELD!: "hold the renoramlization factors unset, as a 'unit' of sorts. Your L above would be renamed `len(str)` and your `111` would be expressed `7len(str)`, i'd think. And hold different renormalization factors different." (2026-12-09)
    * UNIT_WIDTHS+ <- RENORM_ASK! UNITS_HELD!: an unbounded type's width is its unit times its element's width, one unit per type (`len(str)`, `len(bytes)`, `len(list)`, `bits(int)`). Given only a mean size, the maximum-entropy size distribution is geometric, so the width is finite; its logarithmic term is dropped. A `str` of printable characters is 7 `len(str)`, a `list[str]` 7 `len(list)` `len(str)`, and a size an annotation bounds is a number (`Annotated[str, MaxLen(8)]` is 56)
    * POLY_SCORES <- UNIT_WIDTHS+ COMPOSITE+: a width, and so a score, is a polynomial in the units. Its coefficients may be negative: a contract of 7 `len(str)` − log2 k has a negative constant (`formalization.md`, NEGATIVE_CONSTANT)
    * POLY_COMPARE+ <- POLY_SCORES: every unit is at least 0. Two scores compare at every value of the units where their difference's coefficients share a sign, a negative constant included. Otherwise the comparison is mixed, and it reports where it turns only for one unit whose coefficients change sign once (`len(str)` > 3); `(len(str) − 1)^2` has mixed signs and never turns, and with two units the turn is a curve (`formalization.md`, 7cf68f0: POLY_TURNS)
    * UNION_SUM+ <- POLY_SCORES: a union of members in different units is their sum. The true width lies between the widest member and it plus 1 bit, so the sum overestimates by at most the narrower member and underestimates by at most 1 bit, where a member is under 1 bit (`str | None` at `len(str)` = 0) (`formalization.md`, 7cf68f0: UNION_ERROR)
    * CALLS_LIMITED!: "the space of 'possible calls' is limited. If a caller simply passes its inputs to a sub-interface, the relative entropy is zero." (2026-12-09)
    * DECLARED_INCONSISTENT <- CALLS_LIMITED! WIDTH_TABLE+: priced against declared types, `print("done")` costs the cap (`print` takes `object`) and a pass-through wrapper `f(msg: str)` of it 7 `len(str)`: the price follows the annotation, not what is done with the string
    * PARAM_SETS+ <- CALLS_LIMITED! DECLARED_INCONSISTENT: a parameter has its declared values, the accepted values among them (the rest reach an error), and a partition of the accepted values into the classes the callee tells apart (its branches)
      * CHOICE_REF? <- CHOICE+ INFERENCE_BOUNDED: what CHOICE measures an argument against. The uniform distribution over the k classes gives INFERENCE_BOUNDED's bound of log2 k; the classes' shares of the accepted values give CHOICE's 0 for a caller's own input. Only equal classes give both (`formalization.md`, REF_CONFLICT); the owner's ruling closes it
      * CHOICE_CLASSES+ <- CALLS_LIMITED! CHOICE+: CHOICE_REF's answer: CHOICE is measured over the classes told apart: an argument whose inferred type meets j of the k classes pays log2(k/j). A caller's own input (j = k) pays 0, a literal (j = 1) log2 k, `None` to an `if x is None` 1 bit (`formalization.md`, CLASS_LEVEL). Measured over values, by each class's share, a class small by count would cost its rarity: that `None`, and every `= None` default, about 7 `len(str)`
      * ERROR_CLASS? <- CONTRACT+ PATHS+: whether a value the callee rejects is a class it tells apart. PATHS counts the `raise` as a path, as a class would be; CONTRACT needs it not to be, since otherwise accepted is declared and the contract's bits are paid per call as choice. The owner's ruling closes it
      * ERROR_NOT_CLASS+ <- CONTRACT+ PATHS+: ERROR_CLASS's answer, proposed: a rejected value is no class told apart. Its `raise` is the callee's path, paid by the callee, and what its type fails to say is the contract, paid once by each reader, never per call. Read as a class, every contract is 0, and a stringly mode costs nothing until a caller passes a constant. Checked: read as a class, a rejected value sends the contract mostly to the residue nobody pays (STRINGLY's three-way `mode` gains log2(4/3) of choice, and 5 bits go unpaid), and with rejected values outside the classes, CHOICE_CLASSES meets every desideratum (`formalization.md`, ERROR_SPLIT, ACCOUNT_GRID, fb9fb42)
      * CONTRACT+: a parameter's hidden contract is log2 |declared| − log2 |accepted|, what its type fails to tell a reader; each part that names the interface pays it
      * CHOICE+ <- CALLS_LIMITED!: a call pays its choice, the relative entropy of its arguments against the classes told apart, from the inferred type of each argument; a default is the constant it stands for. An argument of its caller's own input costs 0. Conditional entropy given the caller's inputs is declined: for deterministic code it is always 0
      * WRAPPER_SAME <- CHOICE+ WRAPPER_FLOW+: a wrapper prices a call as its callee does, plus 1 for its name, parameter by parameter. A parameter it passes on, or computes before passing (WRAPPER_FLOW), inherits the callee's sets; one it fixes is chosen once, in the wrapper (`def fast(x): return f(x, mode="fast")` is `f` less `mode`'s log2 k) (`formalization.md`, 7cf68f0: WRAPPER_PARTIAL)
      * WRAPPER_FLOW+ <- CHOICE_CLASSES+: a parameter whose value reaches a callee's parameter through any computation inherits the callee's sets, as if the computation kept its classes. Otherwise a wrapper computing `f(x.lower())` pays nowhere for `f`'s choice and names `f`'s contract to no caller; it overcharges only a computation that merges classes (`formalization.md`, 7cf68f0: WRAPPER_FLOW, design-scorer-lean's proposal)
      * LIBRARY_SETS+: a library callee, whose body is unseen, has its declared sets for finite types; an unbounded parameter is all accepted and none told apart
      * MESSAGE_FREE <- CONTRACT+ CHOICE+ LIBRARY_SETS+: a message or label passed to a callee that accepts any string and tells none apart costs 0 (`print("done")`, `raise ValueError("...")`)
      * STRINGLY <- CONTRACT+ CHOICE+: a `mode: str` the callee splits k ways, raising otherwise, carries a contract of 7 `len(str)` − log2 k for every part that names it, and each call chooses log2 k; as a `Literal`, the contract is 0. A freeform string costs much where it hides a choice
      * INFERENCE_BOUNDED <- CHOICE_CLASSES+: a literal argument and the same text computed (an f-string, an unmarked module constant) differ by at most log2 k, the classes told apart; the contract is paid either way
      * REDACTION_SEEN <- CHOICE+: in `lower-bad-redaction-in-store`, each caller of the store pays the bit of `raw`, passed or defaulted
      * COMPOSER_FREE <- CHOICE+: a composer that passes its inputs to its split parts, nothing crossing the cut, pays 0 in choice. A part's output passed to another is an argument of its inferred type: where it meets j of the k classes the receiver tells apart, the composer pays log2(k/j) (`formalization.md`, 7cf68f0: COMPOSER_CROSSING)
      * STRIP_UNSEEN <- CHOICE+: a computed argument of the declared type costs 0 (`x.strip()` as a `str`), so MISS_STRIP stays, and MISS_TUPLE is untouched
      * ACCEPTED_FOUND?+: the accepted set is found where the rest reach a `raise` in an `if` or `match` on the parameter; where validity is a lookup that raises (`HANDLERS[name]`), it is the lookup's keys, and whether the checker yields them is open; an implementation on the examples closes it
    * INTERFACE_COST? <- WIDTHS+ UNITS_ONE?+: whether naming an interface costs 1 or log2 of the names in scope. In bits, a choice among N names is log2 N, and the 1 mixes units as UNITS_ONE's paths do; it enters SPLIT_ARITH through the composer's names
    * INTERFACE_ONE+ <- UNITS_ONE?+: INTERFACE_COST's answer, proposed: a name keeps its 1 until UNITS_ONE is settled; then log2 of the names in scope is the wiring term in bits, and enters with it
    * UNITS_ONE?+ <- PATHS+ WIDTH_TABLE+: paths count cases and widths count bits. A path stays a count and is weighed by the bits of what it gives: a part with n cases, each giving one of m outputs, has m^n behaviours, of which log2 is n log2 m. Taking log2 of the count instead makes a split never gain (`formalization.md`, SPLIT_IN_BITS). Whether the properties and `calibrate` survive the weights closes it
    * NONLOCAL?+ <- WRAPPER_SAME: a part's price depends on what the parts it names do with what it passes them; whether `score` on `python/tea` stays seconds and stable under it closes it
    * WIDTHS_HOLD?+ <- KEPT_IF+: with WIDTHS in the score, the properties hold, `calibrate` stays 5 of 5, and the examples' agreement does not fall; a run closes it
  * NEXT+ <- EVIDENCE+: what the misses call for, each kept by KEPT_IF -- ontology: kind, lookup, layer reader
    * KINDS_AS_PARTS+ (todo) <- REAL_066: each class, protocol and type alias is a part, scored by the package's kinds it names, as a function is
    * LOOKUPS+ (todo) <- NAMES+ MISS_STRIP MISS_TUPLE STRIP_UNSEEN: a member outside the package (`str.strip`) and a position in a typed tuple are lookups a reader resolves, counted as names are
    * LAYER_READER+ (todo) <- MOVES!: a lift is scored by a reader per layer, its own parts and the interfaces it imports, the layers as `layering/policy.md` declares them
