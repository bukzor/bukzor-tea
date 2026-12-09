# The scorer's formalization, as claims

What an executable model of the score holds open and what it checks, as a
claim ledger (`Skill(llm-claims)`). The scorer's design is [`claims.md`][claims];
a label this ledger does not define is that ledger's. A claim with a test
`test_<label>` in `formalization.certification.d/` is certified by it;
`recertify` reruns them.

> [!DRAFT] agent-authored 2026-12-09 by the session `design-scorer-lean`, vetoable:
> every claim signed `+`, and
> every bare one's derivation. A `!` records the owner's words, quoted, with the
> date they said them.

> [!@bukzor] 2026-12-09: "prefer retcon over scarring": a claim this ledger no
> longer holds is rewritten or removed, not struck.

* MODEL+ <- EXPLORE! AMEND!: an executable model of the score, in Python, in which each design decision held open is a parameter, and each claim of `claims.md` that follows from others is a check over the settings it needs -- ontology: model, parameter, setting, candidate, desideratum, check
  * EXPLORE!: "can we formalize with those questions deliberately held open, as parameters? to help us explore." (2026-12-09)
  * AMEND!: "some way to amend our past decisions then re-check that we haven't invalidated anything important. without it, i worry that it's too easy to miss something in prose" (2026-12-09)
  * CHECKED+ <- AMEND! PLAIN_PYTHON!: a check enumerates every case up to a bound, and a control, a setting known to break the claim, must fail it. Each function of the model is also checked against what it stands for on a case listed out, since a law can hold of a wrong rule. A claim over all numbers, or over every shape (every number of factors, a chain of any length), is checked to a bound and stays `?+` until a proof closes it, written in its test's docstring. Where both sides are polynomials of degree at most d in each variable, agreement on d + 1 values of each is that proof. The owner: "I don't love that we can't express 'for all K'" (2026-12-09)
    * // a weighted `then` missing a term stayed associative; only listing the paths caught it
    * PLAIN_PYTHON!: "let's start with plain-old-python (no hypothesis, z3) with a plan recorded 'if we need to'" (2026-12-09)
    * IF_NEEDED+ <- PLAIN_PYTHON!: the plan for when enumeration fails. `hypothesis`, drawing settings and shapes together, when a grid or bound no longer runs in seconds. `z3`, from pytest, when a `?+` claim over all numbers must close and no hand proof does, or when a grid must be searched instead of enumerated. Lean only once the model stops changing. Stale when a check is skipped or its bound lowered for time
  * SEPARATE!: the formalization is a ledger of its own, beside `claims.md` ("create a new, separate formalization-focused ledger", 2026-12-09)
  * SCOPE+ <- EXPLORE!: the model takes the claims that follow from others. The measurements (CALIBRATE, AGREEMENT, the MISS_ and REAL_ claims), the reading of Python (PART, TEST_BY_NAME, NAME_BY_CHECKER, REACH, LIBRARY_SETS) and the process (KEPT_IF, BLIND_JUDGE) stay out: a run or a judge settles them, a check of the model cannot
  * PARAM_FORMS+: a parameter takes one of two forms. A discrete decision is an enumeration of its candidates. A decision whose interest is which properties can hold together is a set of desiderata, stated as propositions, with its candidates as instances. An unconstrained function is declined as a parameter: nothing can be proved of it
  * WHICH_OPEN+ <- SCOPE+: a decision of `claims.md` is a parameter where a check of PROPERTIES depends on it, and a settled one also where `claims.md` settled it by derivation, so that the check closes it again:
    * settled by derivation: DIRECT (direct or transitive), PER_COMPONENT (per component or per part)
    * settled by judgment: COMPONENT's join, COMPOSITE's combination of paths and names, PATHS's weight (WRITES_COUNTED), the premises of PROPERTIES (PREMISES)
    * held open in `claims.md`, with answers proposed there: CHOICE_REF (CHOICE_CLASSES), ERROR_CLASS (ERROR_NOT_CLASS), INTERFACE_COST (INTERFACE_ONE), and UNITS_ONE, whose candidates are ALGEBRA's
  * ABSTRACTED <- SCOPE+ UNITS_HELD!: PART, WIDTH_TABLE's value for each type, and UNIT_WIDTHS's units stay open with no parameter, since the model never says what a part is, what a type's width is, or what a unit is worth
  * PIPELINE+ <- COMPONENTS+ WIDTHS+: the score is one pipeline: a part's meaning partitions its inputs, the partition is measured, and the measures sum over components and parts -- ontology: partition, algebra, block, core
    * CASES_ARE_CLASSES+: the cases a component tells apart (COMPONENTS) and the classes a parameter's callee tells apart (PARAM_SETS) are one partition of inputs, seen from the part and from one parameter
    * ALGEBRA+ <- PATH_RULES+ WIDTH_TABLE+ UNITS_ONE?+: the path rules are an evaluation in an algebra, a parameter, and UNITS_ONE asks which one the score uses. The candidates:
      * the naturals: sequence multiplies and arms add, counting cases
      * log2: the same rules are WIDTH_TABLE's, a product summing and a union log2 of the sum of 2^width, measuring bits
      * the naturals with each path weighed by the bits of what it gives, UNITS_ONE's proposal: n cases, each giving one of m outputs, weigh n log2 m. It is a WEIGHTED_BLOCK, the width written at the exit
    * SPLIT_IN_BITS <- ALGEBRA+ SPLIT_ARITH SPLIT_LOWERS+: under log2 a split never gains, at any sizes: log2 carries sequence's product to a sum, so the parts sum to the whole, and the composer adds its k names. SPLIT_LOWERS holds only where sequence multiplies, so UNITS_ONE keeps paths as counts
    * REGROUP <- PATH_RULES+: in any algebra, a sequence's paths are unchanged by regrouping it: a block of c1 continuing and e1 exiting paths, then another, gives (c1·c2, e1 + c1·e2), which is associative. MOVE_KEEPS and extracting a function rest on it
    * WEIGHTED_BLOCK <- REGROUP PATHS+: a weight a path accumulates, summed over paths, regroups as well. A block is its continuing and exiting paths, each with their weights summed, and (c1, w1, e1, x1) then (c2, w2, e2, x2) gives (c1·c2, w1·c2 + c1·w2, e1 + c1·e2, x1 + w1·e2 + c1·x2). A width written at an exit is such a weight, as writes counted per assignment would be
    * WRITES_COUNTED <- WRITES_PER_ATTRIBUTE+ REGROUP: PATHS's writes count each attribute once per path, so an attribute assigned in both halves of a sequence counts once, and the weight is a count per attribute, summed. For one attribute a block is (c, v, e, u), its continuing and exiting paths and how many of each assign it, and (c1, v1, e1, u1) then (c2, v2, e2, u2) gives (c1·c2, c1·v2 + v1·c2 − v1·v2, e1 + c1·e2, u1 + c1·u2 + v1·e2 − v1·u2): all pairs of paths but those where neither half assigns it. It regroups
    * SCORE_ALGEBRA+ <- POLY_COMPARE+ ALGEBRA+: the score's codomain is the polynomials in the units with real coefficients, partially ordered by POLY_COMPARE: a commutative ring holding the naturals and log2's values, so a check of PROPERTIES written once runs on counts, bits and polynomials
    * NEGATIVE_CONSTANT <- STRINGLY_SPLIT: a score's coefficients may be negative: STRINGLY_SPLIT's contract, paid by each part naming the interface, has the constant −log2 k. POLY_COMPARE needs no signs, so SCORE_ALGEBRA loses nothing
    * CORE+ (todo): `formalization.certification.d/`, a pytest project. A test module per theory of this ledger holds the model's functions for that theory and the checks of its claims; a setting is a value its checks range over. `test_pipeline.py`, `test_accounting.py` and `test_properties.py` hold theirs. DIRECT, COMPONENT's join and COMPOSITE's combination are parameters of no check yet
  * ACCOUNTING+ <- WIDTHS+ PARAM_SETS+: the entropy accounting of one parameter -- ontology: residue, reference, measure
    * DECOMPOSE <- PARAM_SETS+ CONTRACT+: a parameter's declared width is the sum of three terms, by either of two measures. By count, for k classes: log2(|declared|/|accepted|) + log2 k + log2(|accepted|/k). By share, for an argument uniform over the accepted values: the contract + H(class) + H(argument | class), the chain rule
    * DISPOSITION <- DECOMPOSE CONTRACT+ CHOICE+ MESSAGE_FREE: the first term, the contract, is paid by each part that names the interface; the second, the choice, by each call; the third, the residue, is what the callee never tells apart, and nobody pays it. By either measure the three sum to the declared width
    * STRINGLY_SPLIT <- DISPOSITION STRINGLY: STRINGLY's `mode: str`, split k ways, is the case of residue 0: 7 `len(str)` = (7 `len(str)` − log2 k) + log2 k + 0
    * LITERAL_BOUNDED+: a literal pays at most log2 k, the classes told apart, whatever their sizes, so that writing a constant out never costs more than the choice it makes
    * REF_CONFLICT <- CHOICE_REF? LITERAL_BOUNDED+ CALLS_LIMITED!: measured over values, no reference r over the classes meets both LITERAL_BOUNDED and CALLS_LIMITED's 0 for a pass-through unless the classes are equal in size. A literal in class c pays −log2 r(c), at most log2 k for every c only where r is uniform; a pass-through pays the relative entropy of the classes' shares against r, 0 only where r is the shares
      * // `if s == "":` parts them: under the uniform reference `""` pays 1 bit and a pass-through about 1; under the shares, `""` pays about 7 `len(str)` and a pass-through 0
    * CLASS_LEVEL+ <- REF_CONFLICT: measured over classes, both hold at any sizes. An argument whose inferred type meets j of the k classes pays log2(k/j), the relative entropy of uniform over those j against uniform over all k: a pass-through (j = k) pays 0, a literal (j = 1) log2 k. It is DECOMPOSE's count, as the shares are its share measure, and `claims.md` adopts it as CHOICE_CLASSES
    * ERROR_SPLIT <- DECOMPOSE ERROR_CLASS?: where a rejected value is a class, accepted is declared and the contract is 0. Its bits go to the choice and the residue, mostly the residue, which nobody pays: STRINGLY's 7-bit `mode` split three ways gains log2(4/3) of choice by count, and its residue goes from 0 to 5 bits
    * ACCOUNT_GRID <- ERROR_CLASS? CHOICE_REF? CHECKED+: over every parameter of up to 7 declared values, and six settings (whether a rejected value is a class, by the reference: the classes' shares, uniform over the classes measured over values, or CLASS_LEVEL), the desiderata fail where expected, and the failures are the controls:
      * the shares fail LITERAL_BOUNDED
      * uniform over the classes, measured over values, fails CALLS_LIMITED's 0 for a pass-through
      * CLASS_LEVEL fails none
      * a rejected value as a class adds a failure to each: a parameter that rejects values loses STRINGLY's contract
    * NO_CHAIN+ <- ACCOUNT_GRID: the three terms stay fixed. A chain of any number of terms, each with its payer and measure, would hold open choices nobody has asked about, and its sum is the logs telescoping. A term for what the callee carries into its output, a residue unpaid today, would call for it
  * PROPERTY_CHECKS+ <- PROPERTIES+ WHICH_OPEN+: the model checks MERGE_KEEPS, MOVE_KEEPS and SPLIT_LOWERS over the parameters, so each failure names the setting that causes it. At `claims.md`'s premises, over every part of up to two components naming up to two definitions, the ways of counting names break as follows -- ontology: cut, premise
      * per part: MERGE_KEEPS and MOVE_KEEPS
      * PER_COMPONENT: MERGE_KEEPS (MERGE_SIGNATURE) and MOVE_KEEPS (MOVE_GAPS's second case)
      * SIGNATURE_BY_USE, the rest to the part once: MERGE_KEEPS (REST_EACH)
      * SIGNATURE_BY_USE, each unread parameter on its own: none
      * // SPLIT_LOWERS inside a component is PIPELINE's (SPLIT_IN_BITS); these checks keep every component whole, so its paths cancel
    * PREMISES+ <- PROPERTIES+ PARAM_FORMS+: each property's premise is a parameter, since a check cannot be written without one. `claims.md` chooses the first candidate of each:
      * SPLIT_LOWERS's "a cut that little crosses": the data crossing the cut, counted (SPLIT_CUT)
      * MERGE_KEEPS's "share nothing": no datum in common (SHARE_NOTHING), or also no definition of the package named in common
      * MOVE_KEEPS's "a concern whole": one landing as a component of its own (CONCERN_WHOLE), or one landing anywhere
    * PREMISE_HINGES <- PREMISES+ PER_COMPONENT+ MERGE_SIGNATURE?+ MOVE_ENTANGLED+: three verdicts turn on the readings:
      * where a definition named in common is shared, merging two parts whose signatures name it is outside MERGE_KEEPS, and MERGE_SIGNATURE is no failure. But two parts that both call `log` are outside it too, counting names per part also meets MERGE_KEEPS, and PER_COMPONENT is no longer derived but a choice
      * where only a datum in common is shared, PER_COMPONENT is derived, and MERGE_SIGNATURE fails MERGE_KEEPS until SIGNATURE_BY_USE, with REST_EACH
      * MOVE_GAPS's first case fails MOVE_KEEPS where a concern whole may land anywhere, and is outside it under CONCERN_WHOLE
    * SPLIT_WITHIN <- COMPONENT+ COMPOSITE+: a split gains only inside a component. Across a cut no data crosses, so components already sum, and under every way of counting names each part's signature is part of the whole's, and each component pays at least what it paid
    * REST_EACH <- SIGNATURE_BY_USE+ MERGE_KEEPS+ SHARE_NOTHING+: SIGNATURE_BY_USE as `claims.md` states it fails MERGE_KEEPS by its rest: two parts, each with an unread parameter annotated `Config`, pay `Config` once merged. Counted on its own, an unread parameter is a component of its own in all but paths, and the three properties hold

[claims]: claims.md
