# The seven moves, derived from principles and set against experience

> [!DRAFT] agent-authored 2026-12-10 by `simple-f11n`, vetoable. The
> derivation was first made by hand. "Experience" is `README.md`'s table
> "Each move, and what the model would need to weigh it" (`design-scorer`'s,
> read at e205f57) and the judged pairs under `test/examples/moves/`, of
> which I have read 14 of 43. What of it a model now checks is listed under
> "In the model" below.

> [!@bukzor] 2026-12-10: "What I'd like to eventually see is derivation
> and/or agree/disagree table with design-scorer's table of simplifications
> from principles rather than experience".

## The principles

Those of the blind pass (`~/claude/blind/simpler-formalize-2026-12-10/formalize-simpler.md`),
which the owner accepted before any of the scorer's own work was read:

- STATE: the score is a function of the design alone, so a move and the move
  undoing it change it by opposite amounts
- CASES: each case a part tells apart costs; cases multiply where entangled
  in one part and add across parts
- SPREAD: a thing present in k places where one would do costs k - 1 beyond
  itself: a rule in k sites, a datum used by k parts, k concerns in one part
- BREAK_EVEN: a device that shares (a name, a general rule, a seam) pays a
  fixed price and a price per use, and saves k - 1 copies with their
  agreement; it lowers the score only where the saving is the larger
- SHOWN: what the code tells costs no more than the same thing left for the
  reader to trace

Two consequences used throughout. By STATE no kind of move has a sign: the
sign belongs to one application. And by STATE the moves pair off as
inverses, so each pair has one account, read in both directions: the gain of
one is the cost of the other.

## Each move

For each: what the principles derive, the experience table's row, and where
they part.

- fold and cut, one account
  - derived
    - fold merges two parts into one. It saves the sites that told the two
      apart, and one definition. It costs a bundled concern where the two
      share nothing (SPREAD), cases that now multiply where they are
      entangled behind a flag (CASES), and each user's burden of the
      interface it did not need.
    - so a fold lowers the score only where the two share: one rule stated
      twice becomes one (BREAK_EVEN at k = 2). Where they share nothing it
      never does.
    - cut is the reverse, exactly. A cut along a case (one function with a
      flag becoming two) also restates whatever the two halves have in
      common, a SPREAD cost.
  - experience: fold gains "the rules telling two kinds apart" and costs "a
    kind doing two jobs"; cut gains "the rules saying which job is meant"
    and costs "the seam, more parts"
  - verdict: agree on all four entries, with two additions
    - the table gives no condition for the sign; the principles do: sharing
    - the table's cut omits the restated common part, which is the whole
      cost in `cut/good-report-flag`; and its fold omits "fewer parts",
      which STATE requires as the mirror of cut's "more parts"
- lift and lower, one account
  - the terms. A layer is a level of concern: a shared thing and what is
    built on it, a core and its users (LEVEL_OF_CONCERN). A lowering moves a
    rule into the layer others are built on; a lift moves it out, to what is
    built on top. The general theory's MOVE_LIFT (the skill `formalize`,
    `claims.kb/presentation/`): "Above the layer it leaves, the rule is
    gone, and what that layer owes the moved rule is stated once, as an
    equivalence between the layers. Its cost is that equivalence, which must
    be proved or tested."
  - > [!@bukzor] 2026-12-10, of a formal specification and its
    > implementation: "those are (meant to be) two representations of \"the
    > same\" layer."

    So a formal statement against a fast one is no lift and no lowering.
    It is one rule held twice with its agreement shown, the "checked"
    degree below. An earlier wording here made it a second sense of
    "layer"; MOVE_LIFT's own example and the Python design's table
    (which names FORMAL_AND_FAST for this move) read it that way too.
  - derived: lowered, a rule is stated once where its k users each stated
    it, saving k - 1 copies, where all k want it. What the users now rely
    on is stated once at the seam between the layers and must be shown to
    hold: BREAK_EVEN's fixed price, which is MOVE_LIFT's equivalence. Where
    some users do not want the rule, the shared layer must tell them apart:
    a case in it and a choice at each use. Lifting is the reverse. So the
    rule belongs at the level where its users agree.
  - experience: gains "the rule gone above the layer", costs "the
    equivalence, proved or tested"; today's model scores "zero for a whole
    move, by the third property", and needs "a reader per layer"
  - verdict: agree. An earlier wording here claimed two disagreements, and
    both were misreadings:
    - the table's cost is the fixed price of the seam, derived above. I had
      called a proof or a test "nothing a reader of the code resolves",
      against this file's own account of the checked degree.
    - "zero for a whole move" reports what the scorer does today, in a
      column for that, beside the column for what it lacks. It is right as
      far as it goes: a concern moved whole, its users unchanged, is
      MOVE_KEEPS. A lift or lower pays through the copies and flags it
      changes, which is no whole move.
  - what the principles add
    - the table's cost column names the seam's price and omits what a badly
      placed rule costs, copies or a flag, which is the cost in the judged
      pairs: a rule "restated in every reader" (`lift-bad-stripping`), "a
      flag that the audit and the leak check ... must each pass"
      (`lower-bad-redaction-in-store`), "a rule only the money leaves
      needed" (`lower-bad-money-encoder`)
    - a plain sum over parts ranks all six judged pairs rightly today, so
      "a reader per layer" is not what these need. What a plain sum does get
      wrong is two representations of one layer, which it counts twice
      (`README.md`'s pair 022, a formal reference added beside the
      implementation): that wants one representation counted per layer.
- generalize and restrict, one account
  - derived: k special rules become one general rule. It saves k - 1 copies
    and their agreement. It costs the general rule's mechanism once, a choice
    at each use (which instance), and width for every instance the rule
    admits that no user asked for. At k = 1 it saves nothing and always
    loses. Restrict is the reverse: it saves the unused instances, and costs
    a copy in each user who needed what was narrowed away.
  - experience: generalize gains "the special case's rules", costs "the rule
    for instances nobody asked for"; restrict gains "the narrowed-away
    cases", costs "what they served"
  - verdict: agree, and the table already obeys STATE here: each one's gain
    is the other's cost. The principles add the threshold in k, which
    `generalize/bad-registry-of-one` (k = 1) and `good-one-notify` (k = 3)
    sit on either side of.
- re-represent
  - derived: it is two changes under one name. Removing cases, the invalid
    values gone by construction, always lowers (CASES). Moving what remains
    between shown and hidden lowers only toward shown (SHOWN). Respelling
    the same cases the same way shown changes nothing.
  - experience: gains "the rule true by construction", costs "what must now
    be asserted"
  - verdict: agree on both entries; one cost is missing. A representation
    that hides (an enum as ints, a record as a dict) costs at each use, not
    only in the asserts it forces: `bad-enum-as-ints` has both.
- drop and defer
  - derived: a design that does less scores lower, all else equal, since
    every term of the score counts something present. So a drop of what
    nothing uses is a gain and nothing else. The sign turns on whether the
    thing was needed. Where it was, the need stays and the drop only moves
    it: to each of the k users, who now restate it (SPREAD, k - 1 copies),
    or out of the code's telling, into what a reader must trace (SHOWN). A
    drop is a restriction carried to nothing, and has restrict's account.
  - an earlier wording here said the principles are silent, because STATE
    "compares designs that do the same thing". STATE says no such thing: it
    was the presentation theory's "keeps what the design means", carried in
    unexamined. The owner: "a common simplification is to have a system stop
    doing needless actions. More, i'd think (all else equal) a system that
    does less to rank simpler than one that does more." (2026-12-10)
  - experience: gains "the rule, with its capability", costs "the
    capability"; the model "needs nothing"
  - verdict: agree on the gain, and with "needs nothing", on one condition
    the table leaves unsaid: the users of what is dropped must be inside
    what is scored. Then "the capability" is no separate quantity: a needed
    one reappears as copies or as something untold, and a needless one costs
    nothing. All five pairs read this way by their labels: the cache option
    "no caller asks for" and the flags that "wait until wanted" are gains;
    the check each caller now makes itself and the quoting each row now does
    are copies; the dropped annotations are the same facts, untold.

## The order of the four degrees

`README.md` takes from the presentation theory an order on how a rule may be
held: eliminated, below localized, below checked, below restated.

- derived, for a rule of cost r in k places, with u the price of using a
  name, n of defining one, and a the price of the copies' agreement, shown
  or hidden
  - eliminated: 0
  - localized: r + n + k u
  - checked: k r + (k - 1) a-shown + the check
  - restated: k r + (k - 1) a-hidden
- so eliminated is lowest always. Localized is below checked from k = 2
  wherever a copy with its agreement costs more than a use. Checked is below
  restated only where the check costs less than what hiding the agreement
  costs: the order's last step is conditional.
- experience: the order is taken as given; but `degrees/bad-checked-to-localized`
  is judged the other way, a localization that was worse than the check
- verdict: agree on the first step, conditional on the other two, and the
  judged pairs already hold a counterexample to the unconditional order,
  which I have not read

## In the model

`formalization.md`'s theory FOUNDATION states a design as parts that state
rules and use one another, scores it linearly in prices held as parameters,
and derives each move as a change in that score, at every price
(`formalization.certification.d/tests/test_foundation.py`).

- fold and cut: FOLD_WHERE_SHARED, MERGE_BOUND, CUT_AT_WAIST, MOVE_FREE,
  EMPTYING_MOVE_IS_MERGE, SPLIT_INSIDE. The sharing condition is derived as
  written above. New: merging what shares nothing never lowers the score
  only where a bundled concern costs at least a part, and a cut gains where
  few users need both halves. And both hold only where a use is paid by the
  concern making it, or once per package: paid once per part, parts that
  merely use one thing gain by merging (USE_PER_CONCERN).
- lift and lower: LOWER_WHERE_ALL_WANT, LOWER_FLAGGED. As above: the rule
  belongs where its users agree.
- generalize and restrict: GENERALIZE_THRESHOLD, with the loss at k = 1.
  The width of instances nobody asked for is not modelled.
- drop and defer: DROP_NEEDLESS, DROP_NEEDED_RESTATES.
- re-represent: TELL_WHERE_USED covers shown against hidden, and
  REPRESENTATION_BREAKS_EVEN a second representation of one layer. Cases
  gone by construction are not modelled as a move: they are fewer cases.
- the degrees: BREAK_EVEN is localized against restated. Checked, a copy
  with its agreement shown and a check to pay for, is not modelled.

Against the judged pairs, the theory PRICE_CONE asks whether any prices on
what the scorer counts rank them as judged. Of the 55, fifteen none can
(BLIND_ALONE); with a blind count of untold facts priced, 47 of the 53 the
owner called clear can (UNTOLD_ADMITS).

Stated in the foundation's own prices, a pair is seven counts, three of them
from a blind count of copies, jobs and choices, and the seven rank every
clear pair but one, or two by one count (SEVEN_ADMIT). Every one of those
agreements is admitted, not predicted (`CLAUDE.md` here): the prices are
solved from the same verdicts. What the judged pairs then say of each
principle, by every count (JUDGE_FORCES, FOUR_NEEDED):

- CASES: forced. A case costs.
- SHOWN: a fact traced costs, more than a use, and an annotation that tells
  it is plainly simpler (the two `drop-bad-annotation--*` pairs).
- SPREAD, of a rule: open. An agreement may cost or not.
- SPREAD, of concerns in a part: forced. A bundle costs more than a part.
- a choice: forced, and four cost more than an agreement.
- BREAK_EVEN: open at two users, the threshold of a pair the owner called
  unclear.

Most judged pairs are dominated (MOST_DOMINATED), one side holding no more of
anything counted, so they are evidence that the things counted cost and none
for the ratios between them. The twelve, each built at one threshold, are
the evidence for where moves turn (THRESHOLDS_DECIDED), below.

## By one theory, refuted

> [!DRAFT] agent-authored 2026-12-11 by `simple-f11n`, vetoable.

This section held a theory of three quantities, a case, a use and a fact
traced, with no price on a part, a bundle, an agreement or a telling; and
each move by it. The owner judged twelve pairs it had committed verdicts on
(`formalization.unjudged-predictions.md`), and it is refuted
(`formalization.md`, THREE_REFUTED): it never favoured separating two
concerns that no user needs apart, and the owner calls the separated side
plainly simpler every time.

Where the moves turn, the twelve decide three thresholds by every blind
count (THRESHOLDS_DECIDED, BUNDLE_FORCED):

- fold and cut: a merge of parts that share nothing raises the score, and
  a cut one user crosses lowers it, a bundle costing more than two parts,
  two uses and a case (BUNDLE_FORCED, by a jobs rule amended after the
  verdicts, GLUE). The table's "a kind doing two jobs" is a real price. The
  owner: "Separation of separable concerns always simplifies, I suspect"
  (SEPARATION_ALWAYS, open).
- split inside a concern: open. The splits at two by two, two by three and
  three by three that the owner calls plainly simpler are, by GLUE, cuts
  of a bundle too, and the bundle ranks them.
- lower: a rule two of three users want, lowered behind a flag, raises it.
- the degrees and generalize: sharing a rule of one case between two users,
  and two special rules against one general, stay open; the owner called
  both pairs unclear ties.

## What this shows about the principles

- all seven moves are derived in agreement with experience, each derivation
  adding the condition under which the move pays. The model reproduces the
  derivations for five of them without my hand in it, and for re-represent
  and the degrees in part. That the model agrees with the hand derivation
  is evidence about the arithmetic. Whether either agrees with a judge is
  PRICE_CONE's question, asked so far of one principle.
- the two disagreements first claimed here, on lift and lower and on drop,
  were both mine: a term used before its definition was read, and a
  restriction the principles never stated
- one condition recurs under three names: whether anything needs it.
  Generalize's "instances nobody asked for", restrict's "what they served"
  and drop's "the capability" are the same test, and it can be made only
  where a thing's users are part of what is scored
- nothing above used the owner's picture of clusters and waists. Fold, cut,
  lift and lower redraw the grouping of a fixed design, and the picture
  covers them; generalize, restrict and re-represent change the design
  itself, and what they gain is fewer cases, which no drawing of clusters
  shows.
