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
  * CHECKED+ <- AMEND! PLAIN_PYTHON!: a check enumerates every case up to a bound, and a control, a setting known to break the claim, must fail it. A claim over all numbers, or over every shape (every number of factors, a chain of any length), is checked to a bound and stays `?+` until a proof closes it, written in its test's docstring. The owner: "I don't love that we can't express 'for all K'" (2026-12-09)
    * PLAIN_PYTHON!: "let's start with plain-old-python (no hypothesis, z3) with a plan recorded 'if we need to'" (2026-12-09)
    * IF_NEEDED+ <- PLAIN_PYTHON!: the plan for when enumeration fails. `hypothesis`, drawing settings and shapes together, when a grid or bound no longer runs in seconds. `z3`, from pytest, when a `?+` claim over all numbers must close and no hand proof does, or when a grid must be searched instead of enumerated. Lean only once the model stops changing. Stale when a check is skipped or its bound lowered for time
  * SEPARATE!: the formalization is a ledger of its own, beside `claims.md` ("create a new, separate formalization-focused ledger", 2026-12-09)
  * SCOPE+ <- EXPLORE!: the model takes the claims that follow from others. The measurements (CALIBRATE, AGREEMENT, the MISS_ and REAL_ claims), the reading of Python (PART, TEST_BY_NAME, NAME_BY_CHECKER, REACH, LIBRARY_SETS) and the process (KEPT_IF, BLIND_JUDGE) stay out: a run or a judge settles them, a check of the model cannot
  * PARAM_FORMS+: a parameter takes one of two forms. A discrete decision is an enumeration of its candidates. A decision whose interest is which properties can hold together is a set of desiderata, stated as propositions, with its candidates as instances. An unconstrained function is declined as a parameter: nothing can be proved of it
  * WHICH_OPEN+ <- SCOPE+: a settled decision of `claims.md` is a parameter where a check of PROPERTIES depends on it, or where `claims.md` settled it by derivation, so that the check closes it again:
    * settled by derivation: DIRECT (direct or transitive), PER_COMPONENT (per component or per part)
    * settled by judgment: COMPONENT's join, COMPOSITE's combination of paths and names, the path algebra (ALGEBRA), and the 1 a name costs (INTERFACE_COST)
    * held open in `claims.md`: CHOICE_REF, ERROR_CLASS, UNITS_ONE
  * ABSTRACTED <- SCOPE+ UNITS_HELD!: PART, WIDTH_TABLE's value for each type, and UNIT_WIDTHS's units stay open with no parameter, since the model never says what a part is, what a type's width is, or what a unit is worth
  * PIPELINE+ <- COMPONENTS+ WIDTHS+: the score is one pipeline: a part's meaning partitions its inputs, the partition is measured, and the measures sum over components and parts -- ontology: partition, algebra, core
    * CASES_ARE_CLASSES+: the cases a component tells apart (COMPONENTS) and the classes a parameter's callee tells apart (PARAM_SETS) are one partition of inputs, seen from the part and from one parameter
    * ALGEBRA+ <- PATH_RULES+ WIDTH_TABLE+: the path rules are an evaluation in an algebra, a parameter. In the naturals, sequence multiplies and arms add, counting cases. Under log2 the same rules are WIDTH_TABLE's: a product sums, and a union is log2 of the sum of 2^width, measuring bits. UNITS_ONE asks which algebra the score uses
    * REGROUP <- PATH_RULES+: in any algebra, a sequence's paths are unchanged by regrouping it: a block of c1 continuing and e1 exiting paths, then another, gives (c1·c2, e1 + c1·e2), which is associative. MOVE_KEEPS and extracting a function rest on it
    * SCORE_ALGEBRA+ <- POLY_SCORES: the score's codomain is an ordered commutative semiring, a parameter, so a check of PROPERTIES written once holds of counts in ℕ and of the polynomials in units
    * CORE+ (todo): `formalization.certification.d/`, a pytest project. A test module per theory of this ledger (`test_pipeline.py`, `test_accounting.py`, `test_properties.py`) holds the model's functions for that theory and the checks of its claims; a setting is a value its checks range over
  * ACCOUNTING+ <- WIDTHS+ PARAM_SETS+: the entropy accounting of one parameter -- ontology: residue, reference, measure
    * DECOMPOSE <- PARAM_SETS+ CONTRACT+: a parameter's declared width is the sum of three terms, by either of two measures. By count, for k classes: log2(|declared|/|accepted|) + log2 k + log2(|accepted|/k). By share, for an argument uniform over the accepted values: the contract + H(class) + H(argument | class), the chain rule
    * DISPOSITION <- DECOMPOSE CONTRACT+ CHOICE+ MESSAGE_FREE: the first term, the contract, is paid by each part that names the interface; the second, the choice, by each call; the third, the residue, is what the callee never tells apart, and nobody pays it. By either measure the three sum to the declared width
    * STRINGLY_SPLIT <- DISPOSITION STRINGLY: STRINGLY's `mode: str`, split k ways, is the case of residue 0: 7 `len(str)` = (7 `len(str)` − log2 k) + log2 k + 0
    * LITERAL_BOUNDED+: a literal pays at most log2 k, the classes told apart, whatever their sizes, so that writing a constant out never costs more than the choice it makes
    * REF_CONFLICT <- CHOICE_REF? LITERAL_BOUNDED+ CALLS_LIMITED!: measured over values, no reference r over the classes meets both LITERAL_BOUNDED and CALLS_LIMITED's 0 for a pass-through unless the classes are equal in size. A literal in class c pays −log2 r(c), at most log2 k for every c only where r is uniform; a pass-through pays the relative entropy of the classes' shares against r, 0 only where r is the shares
      * // `if s == "":` parts them: under the uniform reference `""` pays 1 bit and a pass-through about 1; under the shares, `""` pays about 7 `len(str)` and a pass-through 0
    * CLASS_LEVEL+ <- REF_CONFLICT: measured over classes, both hold at any sizes. An argument whose inferred type meets j of the k classes pays log2(k/j), the relative entropy of uniform over those j against uniform over all k: a pass-through (j = k) pays 0, a literal (j = 1) log2 k. It is DECOMPOSE's count, as CHOICE_SHARES is its share
      * // `x: str | None` split by `if x is None`: passing `None` pays 1 bit here and about 7 `len(str)` under CHOICE_SHARES, and so does each `= None` default, the constant it stands for
    * ERROR_SPLIT <- DECOMPOSE ERROR_CLASS?: where a rejected value is a class, accepted is declared, the contract is 0, and its bits move into the choice, paid per call
    * ACCOUNT_GRID+ (todo) <- ERROR_CLASS? CHOICE_REF? CHECKED+: the accounting is checked over a grid of the two decisions `claims.md` holds open, six settings: whether a rejected value is a class, by the reference (the classes' shares, uniform over the classes measured over values, or CLASS_LEVEL). Each claim of this theory is checked at each setting over every small partition, and where it fails is the result. The expected failures are the controls: the shares fail LITERAL_BOUNDED, and a rejected value as a class loses STRINGLY's contract
    * NO_CHAIN+ <- ACCOUNT_GRID+: the three terms stay fixed. A chain of any number of terms, each with its payer and measure, would hold open choices nobody has asked about, and its sum is the logs telescoping. A term for what the callee carries into its output, a residue unpaid today, would call for it
  * PROPERTY_CHECKS+ <- PROPERTIES+ WHICH_OPEN+: the model checks MERGE_KEEPS, MOVE_KEEPS and SPLIT_LOWERS over the parameters, so each failure names the setting that causes it: today's are MERGE_SIGNATURE, MOVE_GAPS and SPLIT_SCOPE -- ontology: cut
    * SPLIT_WITHIN?+ <- COMPONENT+ COMPOSITE+: a split gains only inside a component. Across a cut no data crosses, components already sum, and the split adds a signature. A check of the model closes it

[claims]: claims.md
