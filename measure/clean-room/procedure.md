# procedure: from design to product

[!DRAFT] 2026-12-12, the clean-room session. Vetoable. A procedure someone
could carry out; it is not carried out here.

## The product

A scalar `s(variant)` (lower is better) that:

- **agrees with dominance:** if A beats B on every perturbation, `s(A) <
  s(B)`;
- **is honest about trade-offs:** when neither dominates, it says so and names
  the weight the ranking turned on.

The scalar is the cost under declared default weights. Weights matter only
in trade-offs, and there they are explicit settings.

## Underdefined bits, each with a way to define it

Ordered by dependency. A definition is settled when its check passes.

**1. Search cost.** Missing from `cost = read + edit + n·leak`.
Define it as part of `read`: the read set is all code that no guarantee
excludes. Guarantees are interfaces that hide, checker diagnostics, and
failing tests. An unnamed coupling is expensive because nothing excludes
anything.
*Check, done on paper in `split-test.md` finding 4:* F′ dominates F once the
named row has more cleared consumers than it costs to read. That threshold
can be measured statically, so no weight is needed. At 16 lines it is a near
tie.

**2. Reference changer.** "Cost for whom?" Fix a reference agent: model,
prompt, and tools (search, LSP references and diagnostics, test runner).
These are part of the measure's definition. Changing them is a new version
of the measure.
*Check:* none. This is a stipulation.

**3. Unit.** Tokens the reference agent reads and writes. Admissibility only
compares orderings, so the unit matters only once weights mix terms.

**4. Ground-truth noise.** Agent runs vary. Use repeated runs and medians,
and count a difference as dominance only when it exceeds a measured noise
margin.
*Check:* run-to-run variance on fixed variant-and-change pairs. This is the
step most likely to force a redesign. If the noise swamps differences at
small scale (8 vs 10 lines), the measure is defined only above some program
size, and that size has to be found.

**5. Perturbation space.** "Every R′" can't be enumerated. Sample it:
mutate each test assertion, and have an LLM propose changes to the
requirements from the spec. Dominance shown on a sample is a falsifiable
claim, since one counterexample perturbation removes it, and the error only
runs one way. The cost of reaching R′ is the cheapest correct edit; an agent
run gives an upper bound.

**6. R and don't-care axes.** R starts as tests plus spec. Default: every
observable behavior is cared about, which is the conservative choice for
unsupervised agents. Releasing a don't-care needs a human ruling. Detectors
propose candidates: assertion values that no other requirement depends on,
mutations no test catches, and tests that break under refactors that keep R
satisfied.

**7. Graph nodes and edge labels.** Nodes are AST elements. Edges come from
LSP (definitions, references, diagnostics) and tree-sitter (literals,
clones, parallel case analyses); both are language-agnostic, which serves the
wide domain. The hard label is whether an interface hides its body.
*Check:* give the agent a change with the callee's body hidden. If it
succeeds, the interface hides. Fit a static proxy (types, docstring,
contract tests) to those results.

**8. Detector recall.** Get synthetic ground truth from **reverse
refactorings**: inline a constant, inline a function, replace a named type
with a tuple. Each creates known unnamed couplings and a pair whose expected
dominance is known. Check a sample of those pairs with agents (step 4).
*Check:* recall of the unnamed-coupling detectors on these pairs.

**9. Weights.** These cover change width against program size (from
`split-test.md`), callers `n`, and the transition-cost horizon. Declare
defaults and keep them few.
*Check:* on the trade-off pairs, does one width weight explain the agent
rankings? If not, find the extra weight and record it as a finding.

**10. Proxy selection.** Candidates are graph measures (connascence, decision
scatter, read-set size under guarantees, locality within a function). The
baseline every candidate must beat comes straight from the design: a uniform
sum over decision sites,

    s₀(V) = Σ_d [ |edit(d)| + |read(d)| ]

`d` ranges over the named definitions plus the detected unnamed classes. The
read set is the one under guarantees (item 1). Uniform weighting is the
declared default from item 9.

- *Hard gate:* about zero admissibility violations on the dominance pairs from
  steps 5, 8 and 11.
- *Then:* agreement on trade-off pairs under the default weights.

**11. The owner's pairwise log.** Re-read each judgment as either a
dominance claim, which an agent run should confirm, or a trade-off with a
stated weight. A judgment on a dominance pair that the agents contradict
means one of two things: the owner wants something cost of change leaves
out, or the agent harness is missing a cost. Either is a finding about
`../goals.md` or about step 2.

**12. Goodhart.** An unsupervised agent minimizing `s` will game it, for
example by naming everything or wrapping every literal. Close the loop: let
an agent minimize `s`, measure the result with agents (step 4), and add each
gain in `s` that doesn't show up in agent cost to the benchmark as a
counterexample.
*Check:* the share of `s`-guided refactors that lower agent cost. That share
is the product's headline number.

## Stages

1. On paper: items 1–3; redo the split test.
2. Harness: item 4 (ground truth and noise margin).
3. Benchmark: items 5, 6, 8 and 11 (pairs plus perturbations, labeled
   dominance or trade-off).
4. Proxy: items 7, 9 and 10.
5. Hardening: item 12, repeated until the headline number stops rising.

## Biggest risks

- **Item 4 (noise):** the most likely to force a redesign. Probability about
  40%.
- **Item 11:** the most likely to change `../goals.md`. If it does, that is the
  clean room working: a pairwise judgment the cost model can't explain is
  either an overfit in the judgment or a missing goal.
