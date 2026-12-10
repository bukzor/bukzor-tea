# The scorer's formalization, as claims

What an executable model of the score holds open and what it checks, as a
claim ledger (`Skill(llm-claims)`). The scorer's design is [`claims.md`][claims],
and what "simpler" must mean is [`simpler.md`][simpler]; a label this ledger
does not define is one of theirs. A claim with a test
`test_<label>` in `formalization.certification.d/` is certified by it;
`recertify` reruns them.

> [!DRAFT] agent-authored 2026-12-09 by the session `design-scorer-lean`, vetoable:
> every claim signed `+`, and
> every bare one's derivation. A `!` records the owner's words, quoted, with the
> date they said them.

> [!@bukzor] 2026-12-09: "prefer retcon over scarring": a claim this ledger no
> longer holds is rewritten or removed, not struck.

> [!DRAFT] agent-authored 2026-12-10 by `design-scorer-lean`, vetoable: this
> ledger follows the owner's rules in `simpler.md`'s header, a label renamed to
> what its claim says and a claim stated without incidentals. An arrow carries
> a sigil only on this ledger's own labels, since a copy of another ledger's
> goes stale when it is re-signed.

* MODEL+ <- EXPLORE! AMEND!: an executable model of the score, in Python, in which each design decision held open is a parameter, and each claim of `claims.md` that follows from others is a check over the settings it needs -- ontology: model, parameter, setting, candidate, desideratum, check
  * EXPLORE!: "can we formalize with those questions deliberately held open, as parameters? to help us explore." (2026-12-09)
  * AMEND!: "some way to amend our past decisions then re-check that we haven't invalidated anything important. without it, i worry that it's too easy to miss something in prose" (2026-12-09)
  * CHECKED+ <- AMEND! PLAIN_PYTHON!: a check enumerates every case up to a bound, and a control, a setting known to break the claim, must fail it. Each function of the model is also checked against what it stands for on a case listed out, since a law can hold of a wrong rule. A claim over all numbers, or over every shape (every number of factors, a chain of any length), is checked to a bound and stays `?+` until a proof closes it, written in its test's docstring. Where both sides are polynomials of degree at most d in each variable, agreement on d + 1 values of each is that proof. The owner: "I don't love that we can't express 'for all K'" (2026-12-09)
    * // a weighted `then` missing a term stayed associative; only listing the paths caught it
    * PLAIN_PYTHON!: "let's start with plain-old-python (no hypothesis, z3) with a plan recorded 'if we need to'" (2026-12-09)
    * IF_NEEDED+ <- PLAIN_PYTHON!: the plan for when enumeration fails. `hypothesis`, drawing settings and shapes together, when a grid or bound no longer runs in seconds. `z3`, from pytest, when a `?+` claim over all numbers must close and no hand proof does, or when a grid must be searched instead of enumerated. Lean only once the model stops changing. Stale when a check is skipped or its bound lowered for time
  * SEPARATE!: the formalization is a ledger of its own, beside `claims.md` ("create a new, separate formalization-focused ledger", 2026-12-09)
  * SCOPE+ <- EXPLORE!: the model takes the claims that follow from others. Measurements, the reading of Python (PART, TEST_BY_NAME, NAME_BY_CHECKER, REACH, LIBRARY_SETS) and the process (KEPT_IF, BLIND_JUDGE) stay out: a run or a judge settles them, a check of the model cannot
  * PARAM_FORMS+: a parameter takes one of two forms. A discrete decision is an enumeration of its candidates. A decision whose interest is which properties can hold together is a set of desiderata, stated as propositions, with its candidates as instances. An unconstrained function is declined as a parameter: nothing can be proved of it
  * WHICH_OPEN+ <- SCOPE+: a decision of `claims.md` or `simpler.md` is a parameter where a check of PROPERTIES depends on it, however the ledger stands on it: open, settled by judgment, or settled by derivation, which the check then closes again. The parameters:
    * DIRECT (direct or transitive) and PER_COMPONENT (per component or per part), each derived there
    * COMPONENT's join, COMPOSITE's combination of paths and names, PATHS's weight (WRITES_COUNTED), and the premises of PROPERTIES (PREMISES)
    * CHOICE_REF's reference, ERROR_CLASS's verdict, INTERFACE_COST's price, and UNITS_ONE's algebra (ALGEBRA)
  * ABSTRACTED <- SCOPE+ UNITS_HELD: PART, WIDTH_TABLE's value for each type, and UNIT_WIDTHS's units stay open with no parameter, since the model never says what a part is, what a type's width is, or what a unit is worth
  * FOUNDATION+ <- SIMPLER INVERSES: one model, on which the theories below are to be restated (`formalization.rebuild.md`). A design is parts that state rules and use one another, and its score is linear in a vector of prices, one for each kind of thing a reader resolves. A move is a function from designs to designs, and what it gains or costs is the change in the score, derived at every price -- ontology: rule, price, copy, agreement, user
    * PRICES+ <- UNITS_HELD: the prices are held as parameters, as UNITS_HELD holds the size units: a case told apart, a part with its name, a use of a part, an agreement between two copies of a rule that nothing states, a choice a use makes. A check holds at every price in a range, so what is certified is a claim about ratios. Declined: fixing each price at 1, which decides by fiat what the judged pairs are the evidence for
    * STATE <- INVERSES: the score takes a design and nothing else, so a move and the move undoing it change it by opposite amounts, and no kind of move has a sign of its own
    * INVERSE_MOVES <- STATE: sharing a rule and inlining it again give back the design, so each one's gain is the other's cost
    * BREAK_EVEN <- STATE RESTATED_COSTS NAMES_COST: a rule of r cases stated in k users, shared as a part of its own, changes the score by (part + k use) - (k - 1)(r case + agreement). It falls exactly where the copies saved, each with its agreement, outweigh the part and its uses. With the agreement unpriced, some sharing that pays is counted a loss
    * ONE_USE_LOSES <- BREAK_EVEN: shared for one user, a rule costs a part and a use and saves nothing, at every price
    * LOWER_WHERE_ALL_WANT <- BREAK_EVEN MOVE_KEEPS: lowered into a layer its k users already use, a rule all of them stated saves k - 1 copies and pays nothing, the part existing already. For one user the score is unchanged, which is MOVE_KEEPS
    * LOWER_FLAGGED <- LOWER_WHERE_ALL_WANT: where only w of the k users want the rule, the layer tells them apart, and the score changes by (case + k choice) - (w - 1)(r case + agreement). At w = 1 it rises at every price: a rule one user wants belongs to that user
    * DROP_NEEDLESS <- STATE: a part nothing uses, dropped, lowers the score by all it cost, at every price
    * DROP_NEEDED_RESTATES <- INVERSE_MOVES BREAK_EVEN: a part its k users need, dropped, is restated in each, so the score moves by the opposite of BREAK_EVEN's and falls only where sharing never paid
    * GENERALIZE_THRESHOLD <- STATE: k special rules of r cases, each a part with one user, made one general rule of g cases of which each user chooses an instance, change the score by k choice - (k - 1) part - (k r - g) case. For one special rule, and g at least r, it rises at every price
  * PIPELINE+ <- COMPONENTS WIDTHS: the score is one pipeline: a part's meaning partitions its inputs, the partition is measured, and the measures sum over components and parts -- ontology: partition, algebra, block, core
    * CASES_ARE_CLASSES+: the cases a component tells apart (COMPONENTS) and the classes a parameter's callee tells apart (PARAM_SETS) are one partition of inputs, seen from the part and from one parameter
    * ALGEBRA+ <- PATH_RULES WIDTH_TABLE UNITS_ONE: the path rules are an evaluation in an algebra, a parameter, and UNITS_ONE asks which one the score uses. The candidates:
      * the naturals: sequence multiplies and arms add, counting cases
      * log2: the same rules are WIDTH_TABLE's, a product summing and a union log2 of the sum of 2^width, measuring bits
      * the naturals with each path weighed by the bits of what it gives, UNITS_ONE's proposal: n cases, each giving one of m outputs, weigh n log2 m. It is a WEIGHTED_BLOCK, the width written at the exit
    * BITS_NEVER_SPLIT <- ALGEBRA+ SPLIT_ARITH SPLIT_LOWERS: under log2 a split never gains, at any sizes: log2 carries sequence's product to a sum, so the parts sum to the whole, and the composer adds its k names. SPLIT_LOWERS holds only where sequence multiplies, so UNITS_ONE keeps paths as counts
    * REGROUP <- PATH_RULES: in any algebra, a sequence's paths are unchanged by regrouping it: a block of c1 continuing and e1 exiting paths, then another, gives (c1·c2, e1 + c1·e2), which is associative. MOVE_KEEPS and extracting a function rest on it
    * WEIGHTED_BLOCK <- REGROUP PATHS: a weight a path accumulates, summed over paths, regroups as well. A block is its continuing and exiting paths, each with their weights summed, and (c1, w1, e1, x1) then (c2, w2, e2, x2) gives (c1·c2, w1·c2 + c1·w2, e1 + c1·e2, x1 + w1·e2 + c1·x2). A width written at an exit is such a weight, as writes counted per assignment would be
    * WRITES_COUNTED <- WRITES_PER_ATTRIBUTE REGROUP: PATHS's writes count each attribute once per path, so an attribute assigned in both halves of a sequence counts once, and the weight is a count per attribute, summed. For one attribute a block is (c, v, e, u), its continuing and exiting paths and how many of each assign it, and (c1, v1, e1, u1) then (c2, v2, e2, u2) gives (c1·c2, c1·v2 + v1·c2 − v1·v2, e1 + c1·e2, u1 + c1·u2 + v1·e2 − v1·u2): all pairs of paths but those where neither half assigns it. It regroups
    * SCORE_ALGEBRA+ <- POLY_COMPARE ALGEBRA+: the score's codomain is the polynomials in the units with real coefficients, partially ordered by POLY_COMPARE: a commutative ring holding the naturals and log2's values, so a check of PROPERTIES written once runs on counts, bits and polynomials
    * NEGATIVE_CONSTANT <- STRINGLY_SPLIT: a score's coefficients may be negative: STRINGLY_SPLIT's contract, paid by each part naming the interface, has the constant −log2 k, which POLY_TURNS's sign rule admits
    * SPLIT_EXITS <- SPLIT_ARITH REGROUP: SPLIT_ARITH is exact where every branch but the last continues. An early exit stops the product, the whole being c1·c2 + e1 + c1·e2, and costs the composer a path for each part but the last that may exit: 3 × 4 whose first branch returns early on 2 of its 3 cases has 6 paths against a split's 11, where the rule sees 12 against 10
    * SPLIT_WRITES <- WRITES_COUNTED SPLIT_ARITH: per attribute, writes multiply with paths in the whole, so a split gains sooner, and no split that gains without writes loses with them (to 7 arms a branch). 2 × 3 whose second branch assigns `self.x` on all three arms gains, 12 against 11, where SPLIT_ARITH's 6 against 8 does not
    * UNION_ERROR <- UNION_SUM: priced as a sum, a union of widths a and b errs by at most the narrower above and by at most 1 bit below, since log2(2^a + 2^b) lies between max(a, b) and max(a, b) + 1. It underestimates where a member is under 1 bit: `str | None` by 1 bit at `len(str)` = 0, and by under 0.012 from `len(str)` = 1
    * POLY_TURNS <- POLY_COMPARE: the sign rule holds wherever every unit is at least 0, a negative constant included, since each monomial is then at least 0. "Where it turns" is one point only for one unit whose coefficients change sign once, as Descartes' rule bounds the turns by the sign changes: (`len(str)` − 1)^2 has mixed signs and never turns. With two units it is a curve
    * PYTEST_PROJECT+ (todo): `formalization.certification.d/`, a pytest project. A test module per theory of this ledger holds the model's functions for that theory and the checks of its claims; a setting is a value its checks range over. `test_pipeline.py`, `test_accounting.py` and `test_properties.py` hold theirs. COMPONENT's join and COMPOSITE's combination are parameters of no check yet
  * ACCOUNTING+ <- WIDTHS PARAM_SETS: the entropy accounting of one parameter -- ontology: residue, reference, measure
    * DECOMPOSE <- PARAM_SETS CONTRACT: a parameter's declared width is the sum of three terms, by either of two measures. By count, for k classes: log2(|declared|/|accepted|) + log2 k + log2(|accepted|/k). By share, for an argument uniform over the accepted values: the contract + H(class) + H(argument | class), the chain rule
    * DISPOSITION <- DECOMPOSE CONTRACT CHOICE MESSAGE_FREE: the first term, the contract, is paid by each part that names the interface; the second, the choice, by each call; the third, the residue, is what the callee never tells apart, and nobody pays it. By either measure the three sum to the declared width
    * STRINGLY_SPLIT <- DISPOSITION STRINGLY: STRINGLY's `mode: str`, split k ways, is the case of residue 0: 7 `len(str)` = (7 `len(str)` − log2 k) + log2 k + 0
    * LITERAL_BOUNDED+: a literal pays at most log2 k, the classes told apart, whatever their sizes, so that writing a constant out never costs more than the choice it makes
    * REF_CONFLICT <- CHOICE_REF LITERAL_BOUNDED+ CALLS_LIMITED: measured over values, no reference r over the classes meets both LITERAL_BOUNDED and CALLS_LIMITED's 0 for a pass-through unless the classes are equal in size. A literal in class c pays −log2 r(c), at most log2 k for every c only where r is uniform; a pass-through pays the relative entropy of the classes' shares against r, 0 only where r is the shares
      * // `if s == "":` parts them: under the uniform reference `""` pays 1 bit and a pass-through about 1; under the shares, `""` pays about 7 `len(str)` and a pass-through 0
    * CLASS_LEVEL+ <- REF_CONFLICT: measured over classes, both hold at any sizes. An argument whose inferred type meets j of the k classes pays log2(k/j), the relative entropy of uniform over those j against uniform over all k: a pass-through (j = k) pays 0, a literal (j = 1) log2 k. It is DECOMPOSE's count, as the shares are its share measure
    * ERROR_BITS_TO_RESIDUE <- DECOMPOSE ERROR_CLASS: where a rejected value is a class, accepted is declared and the contract is 0. Its bits go to the choice and the residue, mostly the residue, which nobody pays: STRINGLY's 7-bit `mode` split three ways gains log2(4/3) of choice by count, and its residue goes from 0 to 5 bits
    * ACCOUNT_GRID <- ERROR_CLASS CHOICE_REF CHECKED+: over every parameter of up to 7 declared values, and six settings (whether a rejected value is a class, by the reference: the classes' shares, uniform over the classes measured over values, or CLASS_LEVEL), the desiderata fail where expected, and the failures are the controls:
      * the shares fail LITERAL_BOUNDED
      * uniform over the classes, measured over values, fails CALLS_LIMITED's 0 for a pass-through
      * CLASS_LEVEL fails none
      * a rejected value as a class adds a failure to each: a parameter that rejects values loses STRINGLY's contract
    * WRAPPER_PER_PARAMETER <- WRAPPER_SAME CHOICE_CLASSES: WRAPPER_SAME holds parameter by parameter:
      * a parameter the wrapper fixes is chosen once, in the wrapper's body: `def fast(x): return f(x, mode="fast")` prices a call as `f`'s, less `mode`'s log2 k
      * a parameter the wrapper transforms before passing it on (`f(x.lower())`) inherits nothing: the wrapper tells its values apart in one class, so a caller's literal pays 0, and the computed argument meets every class of `f`, so the wrapper pays 0. The choice is paid nowhere, and `f`'s contract is named by no caller
    * WRAPPER_FLOW+ <- WRAPPER_PER_PARAMETER: a parameter whose value reaches a callee's parameter through any computation inherits the callee's sets, as if the computation kept its classes. It keeps the choice and the contract a transforming wrapper loses, and overcharges only a computation that merges classes
    * COMPOSER_CROSSING <- COMPOSER_FREE CHOICE_CLASSES: COMPOSER_FREE holds where nothing crosses the cut. A part's output passed to another is an argument of its inferred type, and where that type meets j of the k classes the receiving part tells apart, the composer pays log2(k/j), the price of a literal where j = 1
    * NO_CHAIN+ <- ACCOUNT_GRID: the three terms stay fixed. A chain of any number of terms, each with its payer and measure, would hold open choices nobody has asked about, and its sum is the logs telescoping. A term for what the callee carries into its output, a residue unpaid today, would call for it
  * PROPERTY_CHECKS+ <- PROPERTIES WHICH_OPEN+: the model checks MERGE_NEVER_LOWERS, MOVE_KEEPS and SPLIT_LOWERS over the parameters, so each failure names the setting that causes it. At `simpler.md`'s premises, over every part of up to two components naming up to two definitions, and every move MOVE_BETWEEN_BUNDLES admits from such a part, the ways of counting names break as follows -- ontology: cut, premise
      * per part: MERGE_NEVER_LOWERS and MOVE_KEEPS
      * per component (PER_COMPONENT): MERGE_NEVER_LOWERS (MERGE_SIGNATURE) and MOVE_KEEPS (MOVE_GAPS's second case)
      * by use, with the unread parameters' annotations to the part once: MERGE_NEVER_LOWERS (REST_EACH)
      * SIGNATURE_BY_USE, each unread parameter on its own: none
      * once per package: none
      * // SPLIT_LOWERS inside a component is PIPELINE's (BITS_NEVER_SPLIT); these checks keep every component whole, so its paths cancel
    * PREMISES+ <- PROPERTIES PARAM_FORMS+: each property's premise is a parameter, since a check cannot be written without one. `simpler.md` chooses the first candidate of each:
      * SPLIT_LOWERS's "a cut that little crosses": the data crossing the cut, counted (CUT_BY_CROSSING)
      * MERGE_NEVER_LOWERS's "share nothing": no datum in common (SHARING_IS_DATA), or also no definition of the package named in common
      * MOVE_KEEPS's "a concern whole": one landing as a component of its own (CONCERN_IS_COMPONENT), or one landing anywhere; and its "from one part to another": between bundles (MOVE_BETWEEN_BUNDLES), or any move
    * PREMISE_HINGES <- PREMISES+ PER_COMPONENT MERGE_SIGNATURE MOVE_ENTANGLED: three verdicts turn on the readings:
      * where a definition named in common is shared, merging two parts whose signatures name it is outside MERGE_NEVER_LOWERS, and MERGE_SIGNATURE is no failure. But two parts that both call `log` are outside it too, counting names per part also meets MERGE_NEVER_LOWERS, and PER_COMPONENT is no longer derived but a choice
      * where only a datum in common is shared, PER_COMPONENT is derived, and MERGE_SIGNATURE fails MERGE_NEVER_LOWERS until SIGNATURE_BY_USE
      * MOVE_GAPS's first case fails MOVE_KEEPS where a concern whole may land anywhere, and is outside it under CONCERN_IS_COMPONENT
    * SPLIT_GAINS_INSIDE <- COMPONENT COMPOSITE: by paths and names alone, a split gains only inside a component. Across a cut no data crosses, so components already sum, and under every way of counting names each part's signature is part of the whole's, and each component pays at least what it paid. So where nothing crosses a cut, SPLIT_LOWERS needs FIXED_PRICE_KEEPS_MOVES, as INVERSES says
    * REST_EACH <- SIGNATURE_BY_USE MERGE_NEVER_LOWERS SHARING_IS_DATA: an unread parameter's annotation counts on its own, as SIGNATURE_BY_USE has it. Charged to the part once, two parts each with an unread parameter annotated `Config` pay `Config` once merged, and MERGE_NEVER_LOWERS fails; counted on its own, the three properties hold. SIGNATURE_BY_USE's remaining rest fails the same way where a merged part carries once what each part carried: two parts each decorated `@traced` pay `traced` once
    * SHARED_COUNTS <- SHARED_NAME SPLIT_SIGNATURES RESTATED_COSTS RESTATED_STRIP: of the ways to count a name several components share, the properties rule out only per part, and RESTATED_COSTS decides between the others:
      * MERGE_NEVER_LOWERS and MOVE_KEEPS keep every component whole, so once per package and once per component meet them both, and per part fails both
      * a split inside a component adds no names per package. Per component it adds the operations both halves name, and the outside types each half's signature repeats unless WIDTHS prices them: 3 × 4 whose halves read parameters of three outside types is 16 against 12 with the types as names, and SPLIT_ARITH's 10 against 12 left to WIDTHS
      * per package, a rule restated in r readers costs 1 whatever r, so a restatement costs nothing and RESTATED_COSTS fails; per component it costs r
      * so counting per component for operations, with outside annotation types left to WIDTHS, keeps MERGE_NEVER_LOWERS and MOVE_KEEPS, keeps SPLIT_LOWERS past a threshold raised only by the operations both halves name (SPLIT_SIGNATURES), and charges a restatement
    * FIXED_PRICE_KEEPS_MOVES <- FIXED_BUNDLE_PRICE BUNDLING_COSTS: a fixed price for each concern a part bundles beyond its first, added to the counting that keeps the properties (each unread parameter on its own), keeps MOVE_KEEPS for every move MOVE_BETWEEN_BUNDLES admits. It raises a merge of two parts by the price, lowers a cut between two concerns by the price, and leaves a split inside a concern, so SPLIT_ARITH's threshold, unchanged. It is the only price per part that does: a move between bundles keeps the score only where each concern beyond the first costs the same
      * // a price rising per concern (its square) breaks it: moving one of three concerns to a part of one lowers it by 2
      * // unchecked: a cut between concerns adds a name to each caller calling both, so under DIRECT it lowers only where fewer callers call both than the price is worth in names
    * EMPTYING_MOVE_IS_MERGE <- FIXED_PRICE_KEEPS_MOVES BUNDLING_COSTS MOVE_KEEPS: FIXED_BUNDLE_PRICE's agreement holds between bundles only. A move that empties a part of one concern and no unread parameter into a part with one leaves exactly their merge, so no measure keeps that move and raises the merge: MOVE_KEEPS and BUNDLING_COSTS conflict there, whatever the price. Under the fixed price it raises the score by the price, and a move that fills an empty part lowers it by the price. BUNDLING_COSTS is compatible with the properties once MOVE_KEEPS excludes a move that empties or fills a part, which is a merge or a split, as MOVE_BETWEEN_BUNDLES now does
    * RETURN_ELEMENTS?: whether a returned tuple is one output or one per element. As one, COMPONENT joins the statements computing its elements, and the return annotation is paid once. As one per element, each element's component pays its own element's annotation, never the whole tuple's. Charging each element's component the whole return annotation is neither
    * DIRECT_BY_MOVE <- DIRECT MOVE_KEEPS SPLIT_LOWERS: DIRECT is derived from MOVE_KEEPS, and SPLIT_LOWERS admits either count:
      * counted transitively, a split still gains past a threshold that moves with the part's callers: 3 × 4 loses with no caller and gains with two, and 5 × 5 gains with none
      * counted transitively, a move charges the concern's body to the callers of the part it lands in: the score changes by the body times the difference in callers. Counted directly, no move changes it
    * SPLIT_SIGNATURES <- SPLIT_ARITH SIGNATURE_BY_USE CUT_BY_CROSSING COMPOSER_CROSSING: SPLIT_ARITH charges the parts no signature. Under SIGNATURE_BY_USE each part pays the annotations of the parameters it reads, which the whole paid once, so the threshold rises by the package's names that two or more parts read. A datum crossing the cut adds a parameter to the part that reads it and a return to the part that writes it, each paying its annotation, and the composer pays COMPOSER_CROSSING's choice

[claims]: claims.md
[simpler]: simpler.md
