---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.kb/2026-12-11-015-what-no-price-ranks.md
  - measure/simpler.md
  - measure/formalization.md
---

# `name-measures`: measures that should correlate with readable names, in the cone

**Parent:** <https:../moves.md> (the new gate); follows unit 015

## Problem Statement

The owner, 2026-12-11, to unit 015's agent, verbatim:

> It seems to me we can use entropy or some other measure(s) to form
> bounding heuritics.
> Or is that not the case?
> Think on: what are some measures that "should be" correlated with
> "readable" variable names?
>
> as just a few real-world experiences:
>
> - a single-letter loop variable that's used for 1/2 lines is fine,
>   expecially where it's obviously nmemonic: red_rows = [r for r in rows
>   where r.color is RED]
> - variables that are overly long hurt readability by making the code
>   mostly noise that doesn't differentiate anything
> - where there are more variables of import, longer names are more
>   helpful. my intuition is the "good" name length grows by log2 variable
>   count, maybe.
>
> can we perhaps add such measures to "the cone" to allow us to think
> formally about how/whether such measures should interact with the ones
> we already have?

Answer the question first: can such measures bound what unit 015 called
uncountable (TELLING_UNCOUNTED in `simpler.md`), and how far? Then propose
measures, each with why it should correlate with a name that tells, where
it would be gamed, and whether it keeps the properties and TIES as
`simpler.md` states them. Compute them for both sides of the 43 judged
pairs (`measure/test/examples/moves/`), and ask of each whether, added as a
feature beside the scorer's columns, the cone (`formalization.md`,
PRICE_CONE) still admits prices and which pairs it newly ranks; the cone's
inputs are the moves' `rows.json` and
`formalization.certification.d/untold.tsv`. Leave
`measure/test/examples/unjudged/` alone: the owner has not judged it.

The cone and its certification are `simple-f11n`'s: compute in scratch,
and propose what it should add, as a file it can read. Propose ledger
claims for `simpler.md` in its notation, signed `+` or `?+`; edit no
ledger. Write your answer in this file, under Final report.

Scope: this file, and scratch in the repository's `trash/017/`.

## Steps

- [x] Twelve measures over both sides of the 43 pairs, from the sources at the commit "measure moves: brief 017" (`trash/017/names.py`, `names.tsv`)
- [x] Each added to the cone as one feature, on the scorer's committed rows, with its own untold column (S) and with `untold.tsv` in its place (H), ties exact and within half the least margin (`trash/017/cone.py`, `cone.out`)
- [x] What the cone should add: `trash/017/for-simple-f11n.md`

## Decisions

- The rows are read from git, not the working tree, where another session's are in flight.
- The rate, bits a character, is held open and scanned (1, 1.5, 2, 3, 4.7), as `formalization.md` holds its decisions open; the pairs then bracket it.
- A tolerance on ties is asked beside exact ties, since which one a judged tie means decides which measures the cone admits.
- A use's namespace is found by name, not by the checker: an attribute belongs to the smallest class of the package declaring it. That under-counts need, so a bound stays a bound.

## Open Questions

- Does a judged tie mean "scores equal" or "no clear difference"? Exact, the cone admits only a measure with a dead band; within a tolerance, any count of short names. The owner's.

## Final report

**The answer: yes, on one side.** Unit 015 said whether a name tells is uncountable, and that any rule on spelling ranks some renaming a reader calls equal. The first stands; the second was too strong, and the computation is what changed it: a rule on spelling relative to the names it must be told from ranks `bad-names-as-letters` and leaves `equal/renamed` an exact tie. What is countable is a necessary condition. A use picks one name among the N its namespace binds, which takes log2 N bits (the owner's log2 of the variable count; `claims.md` already holds it open as INTERFACE_COST). A name read at r bits a character supplies r × length. Bits short of the need cannot have been told by the name, so they were traced. So syntax bounds the cost of mute names from below. It does not bound it above: `process`, `aaa` and a name that lies all meet their need. And a convention (`x` of a point, `i`) is bits the reader brings, which the count takes for a shortfall.

**The measures**, each a sum over uses of the package's own names (definitions in `names.py`):

| measure | why it should follow a telling name | sign over the 43 (worse side more / equal / simpler side more / a tie broken) | in the cone, ties exact |
| --- | --- | --- | --- |
| `chars`, name length | none: the control, a grade of spelling | 28 / 1 / 11 / 3 | a price above 0 contradicted |
| `letters`, uses of a name of 1 or 2 characters | the rule on spelling alone | 14 / 28 / 0 / 1 | cannot rank the letters: `n` for `count` breaks `equal/renamed` |
| `mute`, those uses weighed by log2 N | need, with no supply | 13 / 29 / 0 / 1 | the same |
| `short@r`, Σ max(0, log2 N − r × length) | bits the name cannot have told | at r = 2: 3 / 40 / 0 / 0 | at r = 2: **all 43 admit prices (H); 42 (S), the lambdas left**; price above 0 forced, unbounded above |
| `near@r`, as `short`, a local's need log2(1 + the other locals met since its last occurrence) | the owner's "used for 1/2 lines" | at r = 2: 2 / 41 / 0 / 0 | as `short@2` |
| `long`, Σ max(0, words − 1 − log2 N) | noise: words beyond the need | 1 / 42 / 0 / 0 | permitted, forced by nothing |
| `shared`, words most of the namespace's other names also hold | noise that "doesn't differentiate anything" | 2 / 41 / 0 / 0 | permitted, forced by nothing |

- **The owner's three experiences.** A loop variable alone in its scope (`[r for r in rows if ...]`) has N = 1 and needs 0 bits at any length: fine, by construction. "Good length grows by log2 of the count" is the floor, log2 N / r. Over-long names: the 43 pairs hold no evidence. `long` counts on one pair, and wrongly: `weight_kg` alone in its scope, whose second word tells a unit. A name describes beyond picking, so need bounds a name from below only; `shared` is the better candidate for noise and is exercised by two pairs.
- **The rate is bracketed by two pairs**: one character suffices among 3 locals (`n` in `equal/renamed`) and not among 8 module names (the letters), so log2 3 ≤ r < 3 bits a character while ties are exact. Below it the tie breaks; from 3 up, nothing is short anywhere in the 43, the letters included: letters are a perfect code for 26 things. This is the honest size of the result: at these packages' scale, entropy sees the letters only at a rate near prose's, and one pair forces the price.
- **What the cone says of interaction.** Ties exact, `equal/renamed` allows a name measure a price only if it is equal across that renaming, so the measure is a band, zero for every adequate name, never a grade: the owner's "bounding heuristics", derived. Ties within half the least margin, every short-name measure ranks the letters and `chars` is permitted. No short-name measure counts more on a side judged simpler, in any pair. And nothing bounds a name price above or against another price: no pair trades a name for structure, so the feature is orthogonal to the rest, fitted by one pair.
- **A false agreement**: `cut/bad-point-in-x-and-y`'s worse side counts 21 bits short, its classes `X` and `Y` among 7 module names. The judge's reason there was the cut; the names are conventions.

**Properties and TIES** (`simpler.md`). INVERSES holds: a function of the text. Where no name is short the measure is 0 and every property holds. Where one is, need follows the namespace's size, so a merge of two parts sharing nothing lowers it by log2(N / (N − 1)) for each use of a short module name, against MERGE_NEVER_LOWERS, and a split raises it: it is a wiring term, as SUM_OR_WIRING expects of one. `near` keeps a merge and a move for locals, a part's own order moving with it. TIES: `equal/reordered` always; `equal/renamed` from r = log2 3.

**Gamed** by padding (`aaa` meets any need a letter fails), by any word, by a lie, and by shrinking a namespace (a lambda's or a comprehension's scope). It is a floor on a presumption (PRESUMED_CHECKED), no score of names.

**Pairs that would make it interact**, each a price the cone cannot now reach: a restated constant against the constant bound to `K` (a short name against an untold fact); `r` against `row` in a comprehension, expected a tie (the band's lower edge); a function of 3 lettered locals against one of 12 (the log2 growth); names padded with words every sibling shares, against the same names without (noise); a good split whose parts are lettered, against the unsplit (a short name against a part).

**Claims proposed** (`simpler.md`; the coordinator files, and quotes the owner's three experiences as `!` beneath the first):

* NAME_NEED?+ <- NAME_TELLS ENTROPY_ASK: a use picks one name among the N its namespace binds, log2 N bits. A name supplies its length at a rate, and the bits it is short are traced. A name alone in its scope needs none, however short
* NAME_FLOOR+ <- NAME_NEED TELLING_UNCOUNTED: bits short are countable and bound what mute names cost from below, a convention aside. Nothing countable bounds it above: a name that meets its need may tell nothing, or lie
* TELLING_UNCOUNTED, amended: "any rule on spelling" becomes "any rule on spelling alone"; a rule on spelling against the names it must be told from keeps the judged renaming a tie
* TIES_BAND+ <- TIES NAME_FLOOR: where a tie scores equal, a measure of names is priced only if it is equal across a renaming judged a tie: a band, zero for every adequate name, never a grade of names
* TIE_EXACT? <- TIES READER_EVIDENCE: whether a judged tie means the measure is equal, or differs by less than any judged difference. The owner's ruling closes it
* LONG_UNJUDGED? <- NAME_NEED: an over-long name is noise, and no judged pair holds one. Need does not bound a name above, since a word may describe what picking does not need (`weight_kg`); words every sibling shares may. A pair of padded names closes it
* NAME_PRICE_FREE <- NAME_FLOOR: one pair forces a price on bits short, and none bounds it above or against another price; a pair trading a short name for an untold fact, a part or a case would
