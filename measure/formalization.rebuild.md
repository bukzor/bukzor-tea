# Rebuilding the scorer's formalization from its foundation

> Superseded in its goal and success line by `formalization.cost-of-change.plan.md`
> (2026-12-12), after the owner made the goal lower cost of change.

> [!DRAFT] agent-authored 2026-12-10 by `simple-f11n`, vetoable. This
> session's plan for `measure/formalization.*`. It replaces a first plan of
> the same morning ("reshape"), which proposed before changing, wrote for the
> owner, and kept what existed; the owner corrected all three, below. Its one
> sub-agent unit stalled having written nothing, and is removed.

## The owner's rulings, 2026-12-10

Quoted from the owner's replies to this session's `/align` pass.

> [!@bukzor] of what "simpler" is: "simpler is a nearly geometrical property.
> If we diagram everything, is it a ball of hair or are there clusters with
> thin \"waists\" between? A simple design has sections that are read and
> \"grokked\" easily and quickly and correctly. A simplifying change makes
> those sections larger/more numerous, comprising more of the total system."
> Of a blind reader's judgment as the meaning of simpler: "That doesn't read
> true to me", though "perhaps I see what's gestured at".

> [!@bukzor] of this session's license: "You're the expert." The ruling that
> the formalization is now this session's "was meant to be an invitation to
> do what you will, according to the good judgement demonstrated thus far.
> Note: not (necessarily) according to the concrete judgements thus far." And
> "\"yours\" means \"full freedom to retcon to what you would/should have
> built\"".

> [!@bukzor] of reorganizing or replacing: "Either. Your call. Do what's
> best." "I see no material difference between the two. The end result
> \"should be\" the same." "Come to me if/as there's no clear domination
> and/or my prior preferences rulings don't cover it. You may get my
> attention by running `alert`."

> [!@bukzor] of tools: plain Python and pytest only is "not mine. You should
> be working from your own proposal, accepted (not stipulated) by me, your
> \"tooling\" theory, written prior to blind lift. With z3 and some other
> tools carrying acceptance rules for \"when to buy\"."

> [!@bukzor] of who it is written for: "All! 1. agents 2. experts in the
> field 3. formal systems 4. myself -- last, as simplifications of the
> above". "I'd prefer you write clearly for yourself and/or reviewing
> experts." The owner's own reading is "a tertiary concern, here, now", to be
> met later "as theorems relating the full, exact thing to simple python that
> I do read/write"; "If we just avoid creating new barriers to that eventual
> goal, that's more than good enough for now."

> [!@bukzor] of adding only what fixes a named example: "Too conservative,
> too biased to status quo, imo. But it's true that I much prefer to see
> removal, reduction than addition. I hope you do too."

> [!@bukzor] of the blind pass's model (weights set by the judged pairs) and
> of a simpler foundation for the scorer itself: neither is parked. "That's
> what I approved, actually."

> [!@bukzor] of what the formalization is for (a safety net under design
> changes, a way to explore open choices, the place where "what simpler
> means" is decided): "I'm pretty sure it \"should be\" usable (as a basis)
> for all of those, and will be."

> [!@bukzor] of the cone, later the same day, as goals to be met
> "eventually": "does it merely locate a region where we satisfice our
> experientially-derived constraints, or does it help us discover a simpler
> set of constraints that locate the same region?" And: "does this help us
> figure out the deeper structure(s) policies that underly the ones we're
> building?" Of "deeper", accepting the reading "a theory and not a fit":
> "you have it already".

> [!@bukzor] 2026-12-11, of the moves judged simpler (`simpler.md`,
> ENABLES_FURTHER): "The deeper unifying principle is that these moves all
> make further simplifications easier to see, implement."

That bears on success below: FOUNDATION derives each move's change locally,
at every price, which is what `simpler.md`'s THIRD_DESIGN asks of a measure
so that the next simplification is found by trying moves.

> [!@bukzor] of whether a well-derived principle that contradicts a judged
> pair may overturn the judgment: "Yes, correct. Especially since those
> judgements were made quickly without a ton of thought or discussion."

The owner's standing priorities, from earlier the same day: "minimality,
correctness, intelligibility".

The tooling theory the owner means is TOOLS in
`~/claude/blind/simpler-formalize-2026-12-10/formalize-simpler.md`, staged
there before the blind was lifted: a tool is admitted when its input exists as
committed data and it answers a question that must be answered again on every
change.

## Goal

One foundation, small enough to state on a page, from which the three models
the formalization holds today, the properties of `simpler.md`, and the price
model of the blind pass each follow or attach as a named extension; exact
enough for a formal system, and with nothing in it that the rest does not
need.

## What the cone is for

[!DRAFT] The owner's goal as the session "Cone overview" put it to them and
they accepted it, with what follows from it for this plan.

- A theory and not a fit. A fit is prices that reproduce the verdicts on the
  judged pairs. A theory is a few principles from which the verdicts follow,
  and which commit to an answer on a design nobody has judged.
- The loop runs both ways. The moves derived from the principles is one
  direction (`formalization.moves-derived.md`); the principles recovered
  from the judgments is the other (JUDGE_FORCES). Where the two meet, the
  principle is to be trusted. Where they part, one is wrong, and either may
  be: a pair that contradicts a well-derived principle goes back to a judge
  before the principle is doubted.
- So "42 of 43 admit prices" is no target. A pair the theory cannot rank is
  a finding about the pair or about the theory, and which one is the
  question.
- Fewer things: fewer features and fewer pairs for the same region are the
  plan's "shorter", said of the evidence.
- Unruled, a reading of "Cone overview": the charter's order of audiences,
  agents first, suggests the use, a "simpler" an agent can apply and defend
  without the owner ruling on each case.

## Where it stands

At "measure moves: 012 received" (bcabe73), `recertify
measure/formalization.md` passes 38 tests and certifies 22 of 49 claims. The
ledger holds three models that share no definitions:

- PIPELINE: how the cases a body tells apart combine, and so when a split
  pays
- ACCOUNTING: one parameter's bits, divided among who pays them
- PROPERTY_CHECKS: which ways of counting names keep the merge, move and
  split properties

## Thesis

[!DRAFT] The foundation I would have built, stated to be attacked. Each line
names what would defeat it.

> [!@bukzor] 2026-12-10, of an earlier wording here ("This is your diagram,
> made exact"): "that makes me nervous. It smells like a close fit to my
> most-recent turn, and not to our prior plan, your expert proposal(s)."

The owner was right about the wording and about the centre. The foundation
is the five principles of the blind pass, listed in
`formalization.moves-derived.md`; the graph below is the object they are
stated over, and it descends from that pass's design (facts, data, a
grouping into parts). The owner's picture of clusters and waists is one
consequence, covering the moves that redraw a fixed design and silent on the
moves that change it, as that file's last section shows.

- A design is a graph and a dissection of it. The vertices are the facts a
  reader resolves. An edge joins two facts where resolving one needs the
  other, weighted by how much crossing it must tell: its width. A dissection
  is a tree of nested clusters: package, module, part, component. Defeated
  if a requirement needs something that is neither a fact, a dependence, nor
  a grouping.
- A cluster costs its inside and its waist. A leaf's inside is the
  behaviours it tells apart, which multiply where its facts are entangled
  and add where they are separate; that one asymmetry is the whole reason a
  separation can simplify (BITS_NEVER_SPLIT is its converse). A cluster's
  waist is the width of the edges its boundary cuts. The score is the sum
  over the tree. Defeated if some judged pair needs a cost that is not a
  sum over clusters.
- The three present models are three views of that one object. PIPELINE is
  a leaf's inside. ACCOUNTING is one edge's width and who pays it.
  PROPERTY_CHECKS is how the sum moves when the tree is redrawn over a fixed
  graph.
- The seven moves divide in two. A redrawing keeps the graph and changes the
  tree: fold, cut, lift or lower. A rewrite changes the graph: generalize,
  restrict, re-represent, drop or defer. The properties of `simpler.md` are
  laws of redrawing alone. A cut by case (`cut/good-report-flag`) is a
  rewrite followed by a redrawing, which is why no partition model could
  say it.
- What the code leaves untold is the difference between two graphs: the one
  the code shows and the one that is true. A fact or an edge present in the
  true graph and absent from the shown one costs more than a shown one.
  Simple is then two things at once: the shown graph is the true one, and it
  has thin waists.
- A reader's judgment is evidence about the prices of the units against one another
  (a behaviour, a name, a bit, a hidden edge), never the definition. The
  blind pass's price model attaches here: the judged pairs bound the prices,
  and a pair the bounds leave undecided is a question for a judge.

Open within the thesis, in the order I would settle them:

- whether a waist is paid once, or by each thing that crosses it. Paid per
  crossing, bundling unrelated concerns costs their users naturally, with no
  fixed price added; but MOVE_KEEPS then fails, since a concern's users pay
  for its bundle-mates. MOVE_KEEPS forces the flat price, and it is the
  scorer's brief's, never the owner's. A judged pair moving a concern from a
  bundle of two into a bundle of five tests it.
  For a use the choice is USE_PER_CONCERN's: once per package is the waist
  paid once, per concern is per crossing, and a move is free under both.
  What stays open is the width a user pays for its bundle-mates.
- whether a score is of what is written or a least over what is equivalent.

  > [!@bukzor] 2026-12-10, "a comment, not sure if it's worth admitting":
  > "The \"simplicity\" of a level, in some sense/settings/cases, might be
  > taken as the minimum of all equivalent implementations be it the
  > \"formal\" or the \"fast\" or perhaps further, \"simple-xyz\"
  > implementations."

  Admitted, as two quantities with two payers. I work from: one who uses a
  level pays the least of its representations whose equivalence is shown,
  since they need understand only one; one who keeps the level pays every
  representation written and the showing of their equivalence. The least
  is taken over representations at hand, never over all possible, so it is
  an upper bound that a new representation can only lower. The same holds
  one step down, of a dissection: the code's own grouping is one
  representation, and the least over regroupings is the ball-of-hair test.
  A level whose users are charged the sum, or whose keeper the least, would
  refute this.

## Route

- [x] the foundation as a ledger theory with a model in Python
  - [x] FOUNDATION in `formalization.md`, its model and checks in
    `formalization.certification.d/tests/test_foundation.py`: prices held as
    parameters, and sharing, lowering, dropping and generalizing each derived
    at every price. Six mutations of the model each fail a check.
  - [x] fold and cut, and with them merge, move and split: concerns, whose
    cases multiply inside and add across, and a price per bundled concern
    (CASES, FOLD_WHERE_SHARED, MERGE_BOUND, MOVE_FREE, CUT_AT_WAIST,
    SPLIT_INSIDE). Found: MERGE_NEVER_LOWERS is a bound on two prices,
    bundle at least part; and a cut gains where few users need both halves,
    which is the thin waist of the owner's picture, derived
  - [x] what the code leaves untold: told once against traced by each user
    (TELL_WHERE_USED), SHOWN being a bound on the prices
  - [x] a level's least over its shown-equivalent representations
    (LEAST_FOR_READER, REPRESENTATION_BREAKS_EVEN)
  - nine further mutations of the model: each fails a check, one only after
    an assertion was added for it
- [~] PIPELINE, ACCOUNTING and PROPERTY_CHECKS restated on it, one at a
  time, each claim kept, derived, or cut; `recertify` after each
  - [x] each rooted on it: PIPELINE refines CASES (how cases combine in
    sequence, with exits and weights), ACCOUNTING refines the price of a
    choice, PROPERTY_CHECKS refines the counting of names
  - [x] EMPTYING_MOVE_IS_MERGE derived in the foundation, its older test
    removed; BITS_NEVER_SPLIT rests on SPLIT_INSIDE
  - [x] FIXED_PRICE_KEEPS_MOVES in the foundation: of every charge by the
    number of concerns a part holds, only a fixed price per concern beyond
    the first keeps every move between bundles, with a proof for every
    count; its control, a rising charge; its four older tests removed, the
    merge, cut and split effects being FOLD_WHERE_SHARED, CUT_AT_WAIST and
    SPLIT_INSIDE. Three mutations each fail a check
  - [x] the countings of names (PER_PART to PER_PACKAGE)
    - who pays a use is a parameter of the foundation's score
      (USE_PER_CONCERN). Found: the foundation charged a use once per part,
      the counting PROPERTY_CHECKS shows to break merge and move; a use now
      belongs to the concern making it. Four mutations each fail a check
    - `test_properties.py` keeps its model, as a refinement about Python's
      names: `claims.md`'s SIGNATURE_BY_USE is USE_PER_CONCERN said of an
      annotation, and what is left over is a parameter nothing reads, a
      signature against a body, and an outside type. Two parameters nothing
      reads are two things alike in every respect, which the foundation
      would need a new kind of thing to tell apart, and nothing else needs
      it
  - [x] DIRECT_BY_MOVE: the foundation counts directly by construction, a
    part's score reading that part alone, so MOVE_FREE is its first half.
    Its second half, and its numbers, are the scorer's units and stay
- [~] the price model attached: the judged pairs as data, prices as bounded
  parameters
  - [x] PRICE_CONE over the scorer's own counts, with `z3` admitted for it
    (`test_price_cone.py`): seven pairs no prices rank (BLIND_ALONE); with
    the blind count of untold facts priced, 42 of 43 admit prices
    (UNTOLD_ADMITS). Three mutations each fail a check
  - [x] the pairs' features in the foundation's own terms (rules, copies,
    concerns, uses), where today they are the scorer's columns
    - written before any count came back: each side of a pair is seven
      counts, one for each price of FOUNDATION that a pair can show. From
      the scorer's snapshot: part is its `parts`, case its `paths`, use its
      `names` and `lookups` together. From a blind count by
      `formalization.certification.d/structure.rule.md`: agreement is the
      copies, bundle the jobs beyond a part's first, choice the choices.
      Traced is the untold count. Dropped: the scorer's `branches`,
      `contract`, `objects`, `self_reads`, `self_writes`
    - the question, the owner's of the cone (`formalization.role.kb/charter.md`):
      whether seven counts that each have a derivation rank what eleven
      columns and the untold count rank, 42 of 43; and which of the seven
      the pairs need
    - found of the 43: the seven rank the same pairs. A case and a fact
      traced are needed; a third count is, and the scorer's names serve as
      well as the copies, or better. Over the 55 a bundle and a choice are
      needed too (SEVEN_ADMIT, FOUR_NEEDED)
    - a second blind count of each kind, the untold facts (UNTOLD_COUNTS)
      and the structure (STRUCTURE_COUNTS): every check runs over the four
      pairings, and a claim says only what all four give
    - seven mutations of the cone's model each fail a check
  - [~] for a claim about prices, a proposed pair among them: forced,
    permitted or contradicted (JUDGE_FORCES)
    - [x] the query, and each price's standing by every count: a case and a
      fact traced forced above 0, the other five open
    - [x] the pairs no others force: nine or ten, six by every count
      (FEW_PAIRS_BOUND); and how few pairs bear on prices at all, 12 to 14,
      the rest being dominated (MOST_DOMINATED)
    - [x] the tie `equal/method-or-function`: both sides use the class
      alike, a method through `self` and a function by an annotation, and
      the scorer counts the name written; `design-scorer` has a pointer. Its
      uses are counted equal in every cone here. Left as scored it zeroed
      the price of a use and so forced one on an agreement, which this plan
      reported as a finding until the session "Cone overview" reviewed the
      method at the owner's word
      (`trash/cone-overview/brief-3-review-of-the-cone-method.md`)
    - [x] each threshold FOUNDATION derives, put to the query at its
      smallest instance: of the 43, all six are open by every count. Over
      the 55, three are decided and two stay open (THRESHOLDS_DECIDED). Most judged pairs are
      dominated, so they say what costs and never where a move turns. SHOWN
      needs a count of facts told, which no pair has
    - [ ] the rule for copies: both counters found no line between a
      constant copied and a name used, and the four pairs they count
      opposite ways are there. Deferred: no result here turns on the
      copies now, and a recount is worth its cost once a judged pair does
    - [ ] no pair is held out: the features were chosen, and the rule's
      examples written, with all 43 in view, and two counters agreeing
      measures the rule's clarity. The pairs to judge next are where a
      held-out test comes from, so their counts are fixed before their
      verdicts are read
    - [ ] the pairs to judge next: trades, each built at one threshold with
      nothing else differing, so that its verdict is one inequality between
      prices. Proposed, each a pair of small packages for the blind judge:
      - a rule of one case stated in two users, against the same shared as a
        part: a part and two uses against a case and an agreement
      - the same with three users, which the first then forces or leaves
        open: the first place the theory would commit before the judge does
      - two concerns that share nothing, in one part against two, with no
        user of both: a bundle against a part. `fold/bad-unrelated-into-one`
        is this pair with four untold facts added
      - a rule two of three users want, lowered behind a flag against left
        in the two: an agreement against a case and three choices
      - two special rules against one general rule chosen at each use: a
        part and a case against two choices
      - three cases by three in one part against split in three: three cases
        against two parts and two uses
      These are `design-scorer`'s to build or decline and the owner's
      judge's to read; the coordinator forwarded them as a proposal
- [x] the theory the cone pointed at, built, stress-tested, put to a judge,
  and refuted (the owner, 2026-12-11: "That sounds like a theory we should
  build then stress test")
  - built: a design costs its reader only its cases, its uses and the facts
    it leaves to trace. Its two breaks against the moves were mended by a
    law and an identification, each fitted after the fact
  - committed: nine verdicts on `design-scorer`'s twelve unjudged pairs, and
    three open (`formalization.unjudged-predictions.md`), before the owner
    judged
  - judged: four of the nine refuted and one not borne out, all on
    separation (THREE_REFUTED). `reversals.md` has the error: an open price
    read as zero, against the owner's own BUNDLING_COSTS
  - what the twelve force (BUNDLE_FORCED, HELD_OUT): a price on a bundle,
    above two parts, two uses and a case; a fact traced above three uses.
    FOUNDATION's seven prices rank all 55; six are needed where the unclear
    ties are held equal, and a part's never
  - declined on the way: `design-scorer`'s name measure as a feature of the
    cone (its unit 017), a rate bracketed by the pairs it ranks; a name too
    short to pick its referent is a fact traced. Admitted by pairs of short
    names counted before their verdicts
  - `measure-explainer`'s finding that counts are per function where the
    owner's picture is of sections stands open (GRAIN_UNMODELLED)
- [x] the twelve counted blind as the 43 were, two counters of each kind,
  and the cone restated over the 55 (2026-12-11). This role's own counts,
  made after the verdicts, are gone. What changed: a bundle forced above a
  part, no longer above two parts, two uses and a case; a choice forced;
  three thresholds decided; the splits at 2 by 2 and 2 by 3 ranked by
  nothing counted blind
- [~] the owner's musing, "Separation of separable concerns always
  simplifies, I suspect", made a claim (SEPARATION_ALWAYS, open): in
  FOUNDATION it holds for every number of users crossing a cut exactly
  where a use costs nothing, which makes every waist free; it holds beside
  GEOMETRIC only with a use counted per concern used
- [x] a rule for jobs that a redrawing cannot change, and a blind count of
  the 55 by it (GLUE, 2026-12-11), its examples written before any pair
  was recounted. Both splits are ranked, and a bundle is forced above two
  parts, two uses and a case by every count (BUNDLE_FORCED); a split of
  three by three inside one concern is open again. The two splits are
  admitted, not predicted: the rule was amended after their verdicts
- [~] a held-out test of GLUE (the owner, by
  `/.claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md`),
  ahead of the rest
  - [x] step 1: its two gaps closed and the counting rules frozen at
    75838a3, before any held-out pair was built; the 55's jobs recounted
    by the frozen rule, moving no claim
  - [x] step 4: the cone's verdict on each of the eight, committed before
    the owner judges (EIGHT_PREDICTED); six forced, three of them trades
  - [x] when the owner has judged: each forced verdict marked right or
    wrong beside EIGHT_PREDICTED, and no rule changed to rescue one: four
    right, the product wrong, and by one count the sum's tie wrong; the
    product is `cut/good-untangled--2x2`'s twin, judged the other way
  - [x] the bundle (packet 2): judged a tie, its forced split wrong (b6225dc)
- [x] UNSEEN_CALLERS (`formalization.md`), the premise priced: what a
  library's unseen callers take without needing, counted by
  `formalization.certification.d/callers.rule.md`, frozen at d5b0906 after
  a trial on all 65 judged pairs (admitted). Recounted by the frozen rule,
  the 65 admit no prices, its skip clause read of plain data; not refrozen,
  since the count of things read per purpose (below) subsumes it. No pairs
  built for it
- [~] what explains the prices ([!DRAFT] simple-f11n's route, 2026-12-12;
  READ_FOR_ONE filed in `simpler.md`, its count READS frozen at 7a56298,
  its first packet, reads-1, predicted and sealed at 7969b35, judged
  against it: 2 of 5, the cone 3, READS_1; the owner's reasons point at
  what a reader reads to rule out interference, now and after a change):
  the cone locates prices and explains none, and by the owner's ruling of
  2026-12-12 that is a fit. The route:
  - an account of a reader stated first: a reader comes for one thing and
    pays for each thing they must read to get it. UNSEEN_CALLERS already
    derives a bundle's cost to a library's caller from it
  - each of the seven prices derived as a count in that one unit, so that
    their ratios are fixed by the account and not free
  - the derived prices set against the cone: inside it, the account
    explains the fit; outside it, either the account is wrong or a verdict
    is, named pair by pair for the owner, as the ruling allows
  - committed before the next held-out packet, so that its verdicts test
    the account and not only the prices
  - READS_2 (ad6e6bc) predicted reads-2 (held-out 422d1b3); scored when
    judged
  - a second candidate, waiting on the owner's ruling of unruled 040 item 1
    (whether the goal is "lower cost of change"): the clean-room design
    (`~/claude/blind/clean-room-design-2026-12-12/compare.md`) reached
    READ_FOR_ONE independently, and prices each count at its marginal cost
    of change, measured on a reference agent carrying out changes. That
    would derive the prices from something other than the verdicts, and
    without the owner's time: agents changing each side of the 71 judged
    pairs, their reads and edits counted, the measured prices then set
    against the cone. Its account of a scope, "read is the whole scope",
    is READS_2's locals check (3), which READS_2 found against all six
    small wholes the owner chose; the clean room puts the owner's KISS/Ro3
    reasons in a weight, how widely changes run against size. Not started
    before that ruling, as the coordinator directs (2026-12-12)
- [~] what remains that nothing needs, removed
  - [x] PYTEST_PROJECT, which described the test project the ledger's head
    and the repository's `CLAUDE.md` describe; its one open fact moved to
    WHICH_OPEN
  - [x] four leaves with no test, no citation and nothing resting on them:
    ABSTRACTED, CASES_ARE_CLASSES, SCORE_ALGEBRA, NO_CHAIN (2026-12-11)
  - [ ] the roots MODEL, PIPELINE and ACCOUNTING, and the owner's SEPARATE,
    have no test and nothing outside resting on them. Cutting leaves will
    not make the ledger shorter than the 49 claims it began with. That
    takes PIPELINE, ACCOUNTING and PROPERTY_CHECKS restated as consequences
    of FOUNDATION, claim by claim

`measure/claims.md` and `measure/simpler.md` cite 22 of the present labels.
Each rename or retraction goes to `design-scorer` as a pointer naming old and
new, as it asked.

## Success

> [!@bukzor] 2026-12-10: "What I'd like to eventually see is derivation
> and/or agree/disagree table with design-scorer's table of simplifications
> from principles rather than experience".

Each of the seven moves' gain, cost and sign is derived in the model, as a
test, and set against `README.md`'s table and the judged pairs:
`formalization.moves-derived.md` is that table derived by hand, and the
rebuild succeeds when the model reproduces or corrects each line of it. And:
the foundation fits a page; every surviving claim names what in the
foundation it rests on; `recertify` passes; and the ledger is shorter than
it was. And of the cone: for each principle one can read whether the judge
forces it, permits it or contradicts it, and the fewest features and the
fewest pairs that locate the region are named. And a claim that the page
is a theory rests on predicted agreements only (`CLAUDE.md` here,
"Predicted or admitted", the owner's of 2026-12-11): its verdicts on pairs
not yet judged, committed first and then borne out. Agreement with the 55,
however wide, is admitted. And predicting is not enough: "that would be
simply a fit. A theory has something explanatory that *motivates* a fit,
may even suggest corrections to the thing that's being fit where it
disagrees" (`CLAUDE.md` here, the owner's of 2026-12-12). So the page names
what explains each price it uses, and where that explanation and a verdict
disagree, it says which it holds in error.
