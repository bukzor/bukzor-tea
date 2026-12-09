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

* MODEL+ <- EXPLORE! AMEND!: an executable model of the score, in Python, in which each design decision held open is a parameter, and each claim of `claims.md` that follows from others is a check over the settings it needs -- ontology: model, parameter, setting, candidate, desideratum, check
  * EXPLORE!: "can we formalize with those questions deliberately held open, as parameters? to help us explore." (2026-12-09)
  * AMEND!: "some way to amend our past decisions then re-check that we haven't invalidated anything important. without it, i worry that it's too easy to miss something in prose" (2026-12-09)
  * CHECKED+ <- AMEND!: a check enumerates every case up to a bound, and a control, a setting known to break the claim, must fail it. A claim over all numbers at a fixed shape may be checked by a solver; a claim over every shape (every number of factors, a chain of any length) is checked to a bound and stays `?+` until an induction closes it. The owner: "I don't love that we can't express 'for all K'" (2026-12-09)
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
      * ~~PACKAGE_PIN~~: the package pins Lean v4.36.0 and Mathlib
      * ~~MEALY_SHARED~~: whether the core is the Mealy kernel's
        * // moot in Python; and `Mealy/Machine.lean` is a state, an initial state and a step over arbitrary types, with no finiteness or measure
  * ACCOUNTING+ <- WIDTHS+ PARAM_SETS+: the entropy accounting of one parameter -- ontology: residue
    * DECOMPOSE <- PARAM_SETS+ CONTRACT+: for an argument with the maximum-entropy distribution over the accepted values, the chain rule gives width(declared) = contract + H(class) + H(argument | class)
    * DISPOSITION <- DECOMPOSE CONTRACT+ CHOICE+ MESSAGE_FREE: each bit of a parameter's declared width goes to one account. The contract is paid by each part that names the interface; each call pays its choice among the classes; the residue, H(argument | class), is what the callee never tells apart, and nobody pays it. No bit is counted twice, and none is lost
    * STRINGLY_SPLIT <- DISPOSITION STRINGLY: STRINGLY's `mode: str`, split k ways, is the case of residue 0: 7 `len(str)` = (7 `len(str)` − log2 k) + log2 k + 0
    * REF_CONFLICT <- CHOICE_REF? INFERENCE_BOUNDED CHOICE+: no reference meets both of CHOICE_REF's desiderata unless the callee's classes are equal in size. A literal in class c pays −log2 r(c), which is at most log2 k for every c only where r is uniform over the classes. An argument of the caller's own input pays the relative entropy of the classes' shares against r, which is 0 only where r is those shares. The two coincide exactly where the classes are equal in size
      * // `if s == "":` parts them: under the uniform reference `""` pays 1 bit and a pass-through about 1; under the shares, `""` pays about 7 `len(str)` and a pass-through 0
    * ERROR_SPLIT <- DECOMPOSE ERROR_CLASS?: where a rejected value is a class, accepted is declared, the contract is 0, and its bits move into H(class), paid per call as choice
  * PROPERTY_CHECKS+ <- PROPERTIES+ WHICH_OPEN+: the model checks MERGE_KEEPS, MOVE_KEEPS and SPLIT_LOWERS over the parameters, so each failure names the setting that causes it: today's are MERGE_SIGNATURE, MOVE_GAPS and SPLIT_SCOPE -- ontology: cut
    * SPLIT_WITHIN?+ <- COMPONENT+ COMPOSITE+: a split gains only inside a component. Across a cut no data crosses, components already sum, and the split adds a signature. A check of the model closes it

[claims]: claims.md
