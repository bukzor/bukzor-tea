# design

[!DRAFT] 2026-12-12, the clean-room session. Vetoable. Serves `../goals.md`.

## Commitments (what phase 2 compares against)

1. Better means lower **cost of change**. Reading cold, including search, is
   part of that cost, not a separate quality.
2. Callers are never listed. The measure is compositional and depends only on
   a fragment and the interfaces it uses.
3. Variants are compared under **requirements** (the set of acceptable
   behaviors), not under written criteria. Releasing a don't-care axis is a
   legitimate simplification.
4. The comparison unit is a **perturbation of the requirements**, never a
   named decision. Context (caller count, likely changes) drops out exactly
   where one variant dominates. Elsewhere it is an explicit weight.
5. "Decision" survives only as a static grouping of code sites, named or
   unnamed. The core cost is co-variation that does not go through a
   definition.
6. Each test splits into an assertion (part of the requirements) and a
   harness (a caller).
7. The product is a scalar that must agree with dominance, validated against
   agents actually making changes. Its baseline is `s₀` in `procedure.md`.

## Objects

- **Requirements (R):** the set of behaviors the owner would accept. Written
  acceptance criteria (AC) usually pin some **don't-care axes** to one
  arbitrary value. R leaves those axes open. (The owner, 2026-12-12: an
  important kind of real simplification is changing the AC along a don't-care
  axis so that everything else can simplify.)
- **Variant:** a program whose behavior is in R. Variants are compared under
  R, not under the AC as written.
- **Decision:** a way the required behavior could be different, i.e. a free
  parameter of R. This refines the owner's "something that can change": the
  change has to be to the *behavior*, not the code, or two variants share no
  decisions to compare. A don't-care axis is not a decision. Releasing one
  that the AC pinned removes a decision node, with all of its edges, from
  every variant's graph. That removal is why everything else simplifies.
- **Change δ:** any move from R to some R′, composites included. Adding a
  requirement is also an R′, which covers the case where an axis was "don't
  care *yet*."

## Cost of one change

    cost_V(δ, n) = read_V(δ) + edit_V(δ) + n · leak_V(δ)

- `read`: what must be read, **starting from empty memory**, to make δ
  safely. This is how cost of change relates to reading cold: reading cold is
  not a separate quality but the read term. A warm reader pays at most this
  much. The cold figure is used because it doesn't depend on anyone's memory.
  Agents always read cold. **Search is part of read:** the read set is all
  code that no guarantee excludes. Guarantees are interfaces that hide, checker
  diagnostics, and failing tests. Unnamed couplings are expensive because
  nothing excludes anything.
- `edit`: what must be edited inside V.
- `leak`: the cost, for each caller, when δ crosses V's interface.
- `n`: the number of callers. It is never known (see `../goals.md`).

## Dominance: where callers and likely changes drop out

δ ranges over **perturbations of R, i.e. every R′**, never over named
decisions. Grouping perturbations into decisions before comparing lets the
choice of split leak into the verdict (see `split-test.md`). "Decision"
survives only as a static grouping of code sites (below).

A dominates B when, for every δ, `read+edit` and `leak` are each no greater
in A. Then A costs no more than B for **every** weighting over δ and
**every** n. In that case the number of callers and the likelihood of each
change have no bearing on the ranking.

The inverse: when one variant wins on some δ or term and loses on another,
the ranking flips somewhere. For a single δ, it flips at
`n* = Δ(read+edit) / Δleak`. Only these cases need weights, over δ, over n,
or both.

## Graph

Each variant is one graph:

- Nodes are code elements, plus one node per decision.
- Each edge is labeled must-read or must-edit.

The terms are reach sets in that graph:

- `read` is must-read reach from δ, stopping at guarantees: interfaces that
  hide their bodies, checker diagnostics, failing tests.
- `edit` is must-edit reach.
- `leak` is the part of that reach that crosses the public interface.

Connascence, decision scatter, read-set size and in-function locality are all
projections of this graph.

## Static reduction of decisions

Static analysis can't see R, so it sees decisions only where the code
records them.

- **Named decisions.** A definition (constant, type, function, module) with
  references to it. A checker finds its must-edit set: the references, plus
  any type errors a change causes. Its edit cost is about 1. Its read cost is
  the reach through callers that depend on more than its contract.
- **Unnamed decisions.** Sites that must vary together with no shared
  definition between them: equal literals in compatible contexts, cloned
  code, the same string key at several sites, parallel case analyses over one
  type, encoder/decoder pairs. Only heuristic detectors find these. Their cost
  is the k edits, plus the search for the k-th site, which never ends because
  nothing proves the search complete.
- **Core term:** co-variation that does not go through a definition. Naming a
  decision turns an unnamed class into a definition, so the score drops.

Why the proxy fits the target rather than just being cheap: an agent finds
the must-edit set with the same tools a static analyzer uses (references,
type errors, search). A coupling that static analysis can't see is one the
agent can't find cheaply either, so it costs more to change by the same
mechanism.

Rejected: mining co-changes from version history. It is cheap, but it is
"likely changes" brought back in, which `../goals.md` excludes.

Bridge to R: a decision site whose mutation no test detects is a candidate
don't-care axis. That check is dynamic (mutation testing), and cheap compared
with running agents.

## Tests

Split every test in two:

- **Assertion: what is checked.** This is the written part of R. Each
  assertion pins one decision's value. An assertion that fails under a change
  that keeps R satisfied is pinning a don't-care axis.
- **Harness: how the test reaches the code** (setup, calls). This is a
  caller, and the only kind of caller that can be listed. Harness edits forced
  by an internal change measure `leak` directly. Tests that poke at internals
  are therefore scored as leak, with no extra rule.

A test is a deliberate unnamed coupling: a second, independent record of a
decision. It costs one more edit on each intended change, and in exchange it
caps the search: when it fails, it shows where the coupling is. In the
measure, test sites count toward `edit`, and a coupling a test covers has
bounded search cost.

Read statically, tests also show which decisions touch which sites:

- round-trip tests expose encoder/decoder pairs;
- parametrized tests over several implementations expose parallel structure;
- an expected literal that also appears in the code is one decision recorded
  twice;
- what a test asserts, together with what its harness reaches, bounds the
  sites that encode that decision.

## Stand-in

A static measure `s` is admissible only if, whenever A strictly dominates B,
`s(A) < s(B)`. Admissibility is checked against ground truth: agents carrying
out each δ on each variant, with what they read and edit logged. Cheap
candidates (the projections above) are ranked by how well they agree with it.

## Standing cost and transition cost

The measure is a **standing cost**: a property of one variant, namely what
its future changes will cost. Moving from the current variant to a better
one has a one-time **transition cost**. That includes the callers' migration
when the interface changes (a major revision), which is `n · leak` for that
move. A refactoring pays when the drop in standing cost outweighs the
transition. Releasing a don't-care axis, cutting a major revision, and
ordinary refactoring are all the same move: pick a destination in R, then pay
the transition.

## Open

- **Don't-care discovery:** which axes the AC pinned that R leaves open. Only
  the owner can rule on that, but an agent can propose candidates: a value
  that a test pins and that no other requirement depends on.
- **Granularity:** one definition can bundle several decisions, and one
  decision can be split across several definitions. Literals inside a body
  are finer-grained decision sites. Whether this fine grain is enough is
  untested.
- **Detector recall:** monotonicity under dominance holds only as far as the
  unnamed-coupling detectors find what they should.
- **Sparseness:** over every R′, composites included, dominance mostly
  settles naming moves, and those only above a consumer-count threshold that
  can be measured (`split-test.md` finding 4). Structural moves (factoring vs monolith) usually come
  out incomparable and need a weight. In `split-test.md` that weight was how
  wide changes are compared with the program's size. Whether a single weight
  of that kind is always enough is untested.
- **Edge labels:** whether an interface hides its body, i.e. whether callers
  depend only on its contract. This is the hardest edge label to get
  statically.
