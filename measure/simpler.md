# What "simpler" must mean, as claims

The requirements any measure of simplicity answers to, and where they pull
against each other, stated apart from any implementation. The scorer's design,
`claims.md`, rests on these; its formal model is `formalization.md`. The
notation is `Skill(llm-claims)`.

> [!DRAFT] agent-authored 2026-12-10 by the session `design-scorer`, at the
> owner's direction ("a new, separate claim-ledger about all the conflicting
> requirements around what 'simpler' needs to mean, apart from any
> implementation"), vetoable: every claim signed `+` or `?+`. A `!` records the
> owner's ruling, quoted where the words are theirs; the dates are when they
> said it.

> [!@bukzor] 2026-12-10, of this ledger and `claims.md`: rename a claim
> "actively, aggressively" to keep its label in line with what it says.
> `git log -S LABEL` finds a former name. And: "a claim that *can* go stale
> indicates it was mentioning incidentals where it (presumably) was intended
> to be about invariants". Measurements and history live in the checks and in
> git. ([!DRAFT] vetoable:) Since a label
> then restates its claim, a claim's text says its point in words and names
> another claim only to point at it, never in place of saying what it says.

* SIMPLER+ <- GEOMETRIC: a design is simpler as more of it lies in sections a reader grasps quickly and correctly alone, joined by thin waists; what a section costs is what its reader must resolve, what crosses its waists included. A reader is a knowledgeable Python reader; a part is a piece of code read as one; a concern is code that shares data, and two concerns share none -- ontology: reader, part, concern, seam, section, waist
  * GEOMETRIC!: "simpler is a nearly geometrical property. If we diagram everything, is it a ball of hair or are there clusters with thin \"waists\" between? A simple design has sections that are read and \"grokked\" easily and quickly and correctly. A simplifying change makes those sections larger/more numerous, comprising more of the total system." (2026-12-10, quoted in `formalization.rebuild.md`)
  * SIMPLER_NOT_SMALLER!: "More, simpler parts is often overall simpler. Especially since it makes extraneous/optional parts easier to remove/optionalize" (2026-12-07)
  * STRAWMAN!: the measure is "a sum of a measure f(input entropy, output entropy) across all components" (2026-12-07)
  * ENTROPY_ASK!: of a flag every caller of a lowered store must pass: "wouldn't a simple entropy accounting of arguments catch this?" (2026-12-09)
  * CALLS_LIMITED!: "the space of 'possible calls' is limited. If a caller simply passes its inputs to a sub-interface, the relative entropy is zero." (2026-12-09)
  * RENORM_ASK!: "str has no finite entropy -- can we figure out some kind of measure that accounts for long strings being exeedingly rare, infinite-length strings likelihood zero? But, yes, in general freeform strings should be counted as quite bad entropy. But infinite is unuseful since it doesn't let things be comparable. We need some manner of renormalization..." (2026-12-09)
  * MOVES!: each move of a change of presentation (fold, cut, lift or lower, generalize, restrict, re-represent, drop or defer) is "a 'simplification'", and "it would be excellent if our scorer would/could make them quantitative" (2026-12-08)
  * MOVES_EXAMPLES! <- MOVES: "one or more examples per-move that, to a knowledgeable reader, looks 'obviously better/simpler' after the move / and perhaps some counterexamples of badly-applied moves / then we work toward getting our measure to agree on them" (2026-12-08)
  * REAL_MOVES_DEMOTED! (2026-12-09): "i'm less concerned that the tool agree with my real project's moves -- they have been bad moves. i'm more concerned if you can build a 'clearly wrong' move that scores well or vice versa"
  * FORMAL_SIMPLER?!: a formal reference is simpler than the informal implementation it specifies, though it handles every case exactly. The owner: "i expect the formal one to be simpler, but perhaps not due to handling things exactly" (2026-12-09, of the reference added in `python/` unit 022). The owner reading the two side by side closes it
  * NOT_THE_JUDGMENT!: of a blind reader's judgment as the meaning of simpler: "That doesn't read true to me", though "perhaps I see what's gestured at" (2026-12-10)
  * READER_EVIDENCE+ <- GEOMETRIC NOT_THE_JUDGMENT MOVES_EXAMPLES REAL_MOVES_DEMOTED: a reader's judgment at a glance, blind to which side came after, is evidence of which design is simpler, not what simpler means. Where a measure and a kept judgment disagree, either may be wrong, and the explanation is the finding. A real project's history is no evidence, since its moves may have been bad
  * TIES+ <- MOVES_EXAMPLES: what a reader calls equal (a renaming, a reordering, an equivalent idiom) measures equal, so that a measure is not fitted to one-sided labels (the first judge's finding, 2026-12-08)
  * PROPERTIES+ <- SIMPLER_NOT_SMALLER: any measure keeps three properties, since they are why the criterion was chosen (the scorer's brief, by `gmvc-layers`, 2026-12-07)
    * SPLIT_LOWERS+: splitting a part across a cut that little crosses lowers the measure
    * MERGE_NEVER_LOWERS+: merging two parts that share nothing never lowers it
    * MOVE_KEEPS+: moving a concern whole from one part to another leaves it unchanged
    * INVERSES <- PROPERTIES: a measure is a function of the design, so a change and the change undoing it move it by opposite amounts, and no cycle of changes lowers it. A merge undoing a split that lowered the measure must raise it by as much. So MERGE_NEVER_LOWERS cannot be read as "a merge keeps it": with SPLIT_LOWERS, repeated splitting and merging would lower the measure without bound. Where nothing crosses a cut, SPLIT_LOWERS therefore needs a merge of what shares nothing to raise the measure, a fixed price for each concern a part bundles (FIXED_BUNDLE_PRICE). Without that price, a split there never lowers it (`formalization.md`, SPLIT_GAINS_INSIDE), and SPLIT_LOWERS fails at those cuts
    * CUT_BY_CROSSING+: SPLIT_LOWERS's "a cut that little crosses" is measured by the data crossing the cut, counted
    * MOVE_BETWEEN_BUNDLES+ <- FIXED_BUNDLE_PRICE: MOVE_KEEPS's "from one part to another" is a move from a part that keeps another concern into a part that already holds one. A move that empties its source is a merge, and one into a new part a cut, each governed by MERGE_NEVER_LOWERS or SPLIT_LOWERS
    * SHARING_IS_DATA+ <- SIMPLER_NOT_SMALLER: MERGE_NEVER_LOWERS's "share nothing" is no datum in common. Two parts that name one definition, both calling `log`, share nothing: each is still removable alone, the owner's reason for more parts
  * BUNDLING_COSTS+ <- SIMPLER_NOT_SMALLER: a part a reader can delete alone, its callers aside, is the owner's reason for more parts. So a part bundling concerns that share nothing is worse than the concerns apart: a reader of one must step past the others, and can remove none alone
  * NAMES_COST+ <- SIMPLER: every definition a reader must look up costs them, so a part, a name or a seam that saves the reader nothing is worse than none
  * RESTATED_COSTS+ <- SIMPLER: a rule written in k places costs more than the rule written once and named. The copies must agree, a contract nothing states, and a change must find each one
  * TRACING_COSTS+ <- SIMPLER: an untold fact is an edge the diagram hides, a string key joining its writer and its reader unseen. What the code tells a reader costs less than what the reader must infer or trace: an annotation against an untyped parameter, an enum member against a magic int, a named field against a string key, a call against a name built at run time. A measure prices what is hidden at least as high as what is shown
  * CASES_COST+ <- STRAWMAN: each case a part tells apart costs the reader, however it is spelled: an `if`, a table of lambdas, a dispatch dict, arithmetic on booleans
  * FINITE_PRICES+ <- RENORM_ASK: no price is infinite, a freeform string included, since an infinite price compares with nothing
  * TANGLE_COSTS+ <- SIMPLER: a tangle of simple parts is complex: which parts may name which costs, beyond what each part costs (the scorer's brief, by `gmvc-layers`, 2026-12-07)
  * LAYER_READ+ <- MOVES: a lift or a lower is judged by a reader of one layer, who reads its parts and the interfaces it imports
  * JUDGED <- READER_EVIDENCE BLIND_JUDGE: each pair's label, kept by a blind judge, is the first line of its case's `before/pyproject.toml` under `measure/test/examples/moves/`; what the labels say -- ontology: pair, label
    * JUDGED_SPLIT: `cut/good-report-flag` is simpler cut; `cut/bad-split-by-region`, cut so that each half restates the other's cases, is worse (a weak label)
    * JUDGED_BUNDLE: `fold/bad-unrelated-into-one`, two functions sharing nothing folded behind a flag, is worse
    * JUDGED_RESTATED: `degrees/bad-localized-constant-restated`, a named constant inlined at each use, is worse
    * JUDGED_TOLD: `drop-or-defer/drop-bad-annotations` is worse without its annotations (a weak label); `equal/method-or-function`, a method against the same function taking the object, is a tie
    * JUDGED_SPELLING: `re-represent/bad-names-as-letters`, every name shortened to a letter, is worse; `equal/renamed` is a tie
    * JUDGED_RESPELLED: each case respelled as data is worse: `generalize/bad-rule-table`, `re-represent/bad-branches-as-arithmetic`, `-bad-functions-as-lambdas`, `-bad-dispatch-by-name`, `-bad-enum-as-ints`, `-bad-record-as-dict`; and `re-represent/good-light-as-literal`, a string narrowed to its cases, is simpler
    * JUDGED_GENERAL: `generalize/good-one-notify`, special cases merged into one rule, is simpler; `generalize/bad-registry-of-one`, a registry with one entry, is worse
  * SPLIT_SCOPE? <- SPLIT_LOWERS SIMPLER_NOT_SMALLER NAMES_COST JUDGED_SPLIT: more parts is often simpler, but each split adds a seam a reader crosses. Whether SPLIT_LOWERS holds of every split across a cut little crossed, or only of one that saves more than its seam adds; the owner's "often" allows either reading, and the owner's ruling closes it
  * SPLIT_THRESHOLD+ <- SPLIT_SCOPE: SPLIT_SCOPE's answer, proposed: only a split that saves more than its seam adds lowers. A part telling apart 2 × 2 cases, split into halves of 2 and a composer calling both, adds a part and two names to save nothing
  * FIXED_BUNDLE_PRICE <- BUNDLING_COSTS MERGE_NEVER_LOWERS MOVE_KEEPS JUDGED_BUNDLE: BUNDLING_COSTS wants a merge of concerns that share nothing to raise the measure, and MOVE_KEEPS wants a concern moved whole to leave it unchanged. They agree for every move between bundles, from a part keeping another concern to a part already holding one, exactly when each concern a part bundles beyond its first costs one fixed price; that price raises a merge, lowers a cut between concerns, and leaves a split inside a concern unchanged. At the edges they conflict whatever the price: a move that empties its source leaves exactly the merge of the two parts, and one into a new part their cut. MOVE_BETWEEN_BUNDLES settles the edges -- certified(`recertify measure/formalization.md`: FIXED_PRICE_KEEPS_MOVES, EMPTYING_MOVE_IS_MERGE)
  * NAME_OR_RESTATE?+ <- NAMES_COST RESTATED_COSTS JUDGED_RESTATED: a named constant costs each reader a lookup, while its literal restated costs none, yet the restated literal was judged worse. I work from: k copies of one rule cost more than one name and k uses of it, since the copies' agreement is a contract each reader must check. A pair restating a rule once (k = 2) closes it, by where its judgment falls
  * TOLD_OR_READ?+ <- NAMES_COST TRACING_COSTS JUDGED_TOLD: an annotation is one more name to read, yet the pair without annotations was judged worse; and a method's `self` tells its class unnamed while the function names it, judged a tie. I work from: a reader resolves the types a part handles whether or not they are written, so what is priced is the type, and an untold one is priced higher for the tracing. The two pairs judged together under one price close it
  * SPELLING_OR_MEANING?+ <- TIES JUDGED_SPELLING: a renaming is a tie, yet renaming every name to a letter was judged worse. What a name says is outside a program's structure, and a measure of structure alone ties them. I work from: a name's meaning is out of scope, a known limit. The owner's ruling closes it
  * RESPELL_OR_REPRESENT?+ <- CASES_COST TRACING_COSTS MOVES JUDGED_RESPELLED: if cases cost the same however spelled, a re-representation never simplifies, yet MOVES says it does, and narrowing a string to its cases was judged simpler. I work from: a re-representation simplifies by removing cases, the invalid values gone by construction, and never by respelling the cases that remain; respelled as data, they cost more for the tracing. A re-representation that removes cases and hides the rest closes it, by where its judgment falls
  * GENERAL_OR_SPECIAL?+ <- FORMAL_SIMPLER MOVES JUDGED_GENERAL: generalizing is a simplification, and the formal reference is expected simpler though it handles every case exactly; yet a rule for instances nobody asked for is worse. I work from: a generalization simplifies when its one rule replaces rules the design already had, and costs when it adds instances no caller uses. The owner's reading of FORMAL_SIMPLER closes it
  * SUM_OR_WIRING? <- PROPERTIES TANGLE_COSTS LAYER_READ GEOMETRIC: the properties hold of a sum over parts, and a sum over parts cannot see a tangle, nor a reader of one layer, while GEOMETRIC makes the wiring, the waists between sections, the measure's subject. Which term prices the wiring and keeps the properties; none is proposed
  * MIXED_COMPARE? <- FINITE_PRICES RENORM_ASK: freeform strings are "quite bad", and every price stays finite. Held as a unit of its own (`claims.md`, UNITS_HELD), a string's length leaves some comparisons mixed: one design simpler at short strings, the other at long. Whether "simpler, where strings run under n" is an answer FINITE_PRICES accepts; the owner's ruling closes it
