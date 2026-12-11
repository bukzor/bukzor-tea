---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/simpler.md
  - measure/claims.md
  - measure/README.md
  - measure/formalization.md
  - measure/.claude/moves.kb/2026-12-10-013-untold.md
---

# `what-no-price-ranks`: why two judged pairs defeat every price

**Parent:** <https:../moves.md> (the new gate)

## Problem Statement

The owner, 2026-12-11: "spawn a fable subagent to ponder on that problem:
bad-functions-as-lambdas and bad-names-as-letters can't be fixed by any
price."

Two pairs, judged blind and kept, rank wrongly at every non-negative price
on the scorer's columns, untold facts included (unit 013's report;
`formalization.md`, BLIND_ALONE and UNTOLD_ADMITS): the cases are under
`measure/test/examples/moves/re-represent/bad-functions-as-lambdas/` and
`.../bad-names-as-letters/`, each side's counts in its `rows.json`. Ponder
why, and what follows. Questions to answer, each with your reasoning:

- What does each pair's worse side cost a reader that nothing counted
  sees? Is it one thing or two?
- Is it inside what "simpler" means, by the owner's rulings in
  `simpler.md` (GEOMETRIC, NOT_THE_JUDGMENT, SIMPLER_NOT_SMALLER and the
  rest), or outside it? `simpler.md` holds two open questions on these:
  SPELLING_OR_MEANING and RESPELL_OR_REPRESENT. Answer them, or say what
  would.
- If inside: what feature would see it, stated so that a split, a merge
  and a move keep the properties (PROPERTIES, INVERSES), and so that a
  renaming (`equal/renamed`) still ties (TIES). Say what it would cost to
  count mechanically, and where it would be gamed.
- If outside: what a measure should say of such pairs, and how a "clearly
  wrong move that scores well" of this kind is to be caught, since that is
  the owner's chief concern (REAL_MOVES_DEMOTED).

This is thought, not code. Write your answer in this file, under Final
report, with the strongest position you can defend and what would refute
it. Propose ledger claims, in the notation of `simpler.md`, signed `+` or
`?+`, for the coordinator to file; edit no ledger.

Scope: this file only. Scratch in the repository's `trash/`.

## Steps

- [x] Read both pairs, their rows, the blind judge's words (unit 010) and the two hand counters' (`untold.notes.md`, `untold.2.notes.md`), at the commit "measure moves: 014 amended ... brief 015"
- [x] Two probes, scratch in `trash/015/`: a restated constant bound to a letter, scored; a linter over each worse side
- [x] The answer and the claims proposed, below

## Decisions

- Two probes run, though the brief says thought: each settles in a minute a fact the answer rests on (that a mute name buys UNTOLD's exemption; that a linter sees one pair and not the other).
- No feature is fitted here. Two would rank `bad-functions-as-lambdas` at every positive price (below); neither is shown to be why it was judged worse, so each is proposed `?+` with the pair that tests it.

## Open Questions

- Does "told" mean what a reader can read in place, or what the checker certifies? TRACING_COSTS allows both; on the first a name is inside, on the second outside. The owner's ruling; the whole answer turns on it.

## Final report

**Position.** Both pairs remove what names told and keep every structure counted. That is one thing, and it is inside "simpler"; but whether a name tells is no function of syntax or types, so the scorer cannot count it and should say it presumes it. `bad-functions-as-lambdas` carries a second thing, its layout, which is outside. No price ranks them because they are in the measure's kernel by the ledger's own claims: TIES makes every renaming equal and CASES_COST every spelling of a case, so as worded those two claims forbid the judged ranking, whatever is priced.

**What each worse side costs.**

- `bad-names-as-letters`: `m` is `y = g(x) - h(x); return y + k(y)`. Its reader opens `g`, `h` and `k` to learn what `m` gives; the reader of `total` (`net = subtotal - discount; net + tax(net)`) opens nothing. DIRECT's premise, that a reader of `a` resolves `b`'s interface and not its body, holds only where the interface tells. A name is the told form of what a definition is for; muted, each use is traced to the body. In GEOMETRIC's words the six sections are no longer grasped "alone": the diagram's edges are the same and each waist is as thick as the body behind it.
- `bad-functions-as-lambdas`, four differences: the local `size` is gone, so `tier(weight_kg)` is written twice and the copies must agree (a restatement at k = 2, NAME_OR_RESTATE's closing case, confounded here); the local `base` is gone, so 4.0, 9.0, 20.0 stand unnamed (both hand counters counted them, 3 and 4; the scorer, by unit 013's decision on a constant once in place, 0); each parameter's name is parted from its type, `[float, bool]` joined to `weight_kg, express` by position, and a caller's interface has no parameter names; and the cases sit on one line of 118 columns. The first three are names lost; the fourth is layout.
- So: one thing, a name's telling withheld (muted in one pair, deleted or detached in the other), plus layout in the lambdas.

**Inside or outside.**

- Names, inside. The ledger already prices what code tells against what a reader traces (TRACING_COSTS, JUDGED_TOLD), and an annotation changes a design's structure no more than a name does. The scorer already leans on it: UNTOLD counts a constant "bound whole to a name" as told. Probe: `degrees/bad-localized-constant-restated`'s simpler side with `VAT_RATE` renamed `K` scores 6, as before, against the restated side's 9. So SPELLING_OR_MEANING's working answer, "a name's meaning is out of scope", cannot stand beside UNTOLD. The question splits three ways: whether a name says anything of its referent is inside; which words it uses is outside (TIES, `equal/renamed`); whether it is true is outside any measure of structure, a defect and no complexity, as a false comment is.
- Layout, outside. GEOMETRIC's diagram is unchanged by where code sits on a line, and a formatter undoes it. RESPELL_OR_REPRESENT's working answer holds with a boundary: a respelling costs what it stops telling (a key, a position, a run-time name, a name for an intermediate value) and nothing for its layout; where it hides nothing it ties. This pair does not close that question (it removes no case); the pairs under Refuters would.

**The features, were they counted.**

- A mute name: a use of a package's definition whose name tells nothing is priced as a fact traced (UNTOLD_PRICE) in place of a name's 1. It re-weights the names column by a property of the definition named, counted per component as names are, so a merge and a move keep it as they keep names, a split into mute parts gains less (rightly), and INVERSES holds, the count being a function of the text. `bad-names-as-letters`: 17 uses, 31 against 48 at 2, ranked at every price where traced exceeds told. Only names that cross a waist count (function, class, field, module constant), never a local: `equal/renamed` itself has `n` for `count` and was judged a tie.
- Its cost: the predicate. `Point.x` tells and `process` does not. A rule on spelling (length, a word list) is cheap and wrong at both ends, is gamed by any word (`step2`, `thing`), and ranks some renaming a reader calls equal, which TIES forbids. The honest test is a prediction: shown only the signature, can a reader say what it gives? That is a blind count by rule, as UNTOLD_COUNTS was made, or a model's call per definition: neither deterministic nor fit for `pnpm run check`. A name that lies passes any of them. So: a hand-counted column for the cone, not a column of the scorer.
- For the lambdas, two mechanical counts each rank it at every positive price: an expression written twice in one component (`tier(weight_kg)`; tree equality within a component, properties kept as per-component counts are; a call meant to run twice, `next(it)`, miscounts), and a parameter whose type is told by position in a `Callable` (UNTOLD's field by position, at two or more parameters). Neither is shown to be the judge's reason.

**What the measure should say, and how such a move is caught.**

- "Not told apart", never "equal", where two sides' rows match and their sources differ; a tie agrees only with a judged tie. Such a pair is no evidence on any price, and in `DISAGREE` it is a limit, named, no todo.
- The presumptions stated beside README's "Meaning held fixed": names tell, and the code is formatted and lint-clean. They are checked apart from the score. Probe (`ruff --select E731,E501,N`): E731 flags both lambdas and E501 the line; nothing flags the letters. So a linter catches the lambdas for nothing, and only a judge or a hand count the letters.
- The danger to REAL_MOVES_DEMOTED is not the tie, which rewards nothing. It is a rewarded move done emptily: a constant bound to `K` (the probe: 6 against 9), a split into `step1` and `step2` gaining as one into `parse` and `price`. These are the red team's next pairs, judged blind.

**Refuters.** The owner ruling that told means certified by the checker: names are then outside, the working answer stands, and catching rests on the three bullets above. A one-parameter `tier` as a lambda laid out a case per line, judged clearly worse than its `def`: spelling as an expression costs by itself, against LAYOUT_OUTSIDE and CASES_COST. `price` as a `def` with `size` and `base` inlined, judged a tie: lost locals are not the cost. A split into mute-named parts judged as good as into telling ones: NAME_TELLS is false. A ladder (only the functions muted; only the fields) whose judged cost does not grow with the uses muted: the per-use price is wrong.

**Claims proposed** (for `simpler.md` unless marked; the coordinator files):

* NAME_TELLS?+ <- TRACING_COSTS GEOMETRIC JUDGED_SPELLING: a definition's name is the told form of what it is for. A reader meeting a name that tells stops at the waist; one meeting a name that tells nothing reads the definition, so the section grasped alone is both parts. A muted name is an untold fact at each use. The owner's ruling on whether told means read in place or certified closes it
* MUTE_NOT_WORDS+ <- NAME_TELLS TIES: SPELLING_OR_MEANING's answer, proposed: whether a name says anything of its referent is inside what simpler means; which words say it is outside, so a renaming between names that tell alike ties; whether it is true is a defect, outside any measure of structure
* TIES, amended: "a renaming" becomes "a renaming between names that tell alike"
* TELLING_UNCOUNTED+ <- NAME_TELLS TIES: whether a name tells is no function of syntax or types (`x` tells of a point, `process` of nothing), and any rule on spelling ranks some renaming a reader calls equal. A mechanical measure presumes names tell and says so; a judge or a blind count by rule sees the rest
* RESPELL_HIDES?+ <- RESPELL_OR_REPRESENT TRACING_COSTS CASES_COST: a respelling of the cases that remain costs what it stops telling, a name for an intermediate value included, and nothing else; where it hides nothing it ties
* LAYOUT_OUTSIDE?+ <- GEOMETRIC: where code sits on its lines is no part of a design: the diagram is unchanged and a formatter undoes it. A reader's judgment of layout is no evidence of which design is simpler
* BLIND_NOT_EQUAL+ <- TIES READER_EVIDENCE: two designs differing in nothing a measure counts are not told apart by it, which is no finding that they are equal; such a judged pair bears on no price
* PRESUMED_CHECKED+ <- REAL_MOVES_DEMOTED TELLING_UNCOUNTED LAYOUT_OUTSIDE: what a measure presumes of its input (names tell; formatted, lint-clean) is checked apart from the score, by a linter where one sees it and a judge where none does; a wrong move inside a presumption is caught there
* (`claims.md`) NAMES_PRESUMED_TELLING+ <- DIRECT UNTOLD NAME_TELLS: DIRECT's reader stopping at an interface, and UNTOLD's constant told by the name it is bound to, each presume the name tells; a letter buys both (`K = 0.2` scores as `VAT_RATE = 0.2`)
* (`claims.md`) COPY_IN_COMPONENT?+ <- RESTATED_COSTS UNTOLD: an expression written twice in one component is a copy that must agree, an untold fact. The pair `price` with `tier(weight_kg)` twice against `size` named, nothing else changed, closes it and NAME_OR_RESTATE at k = 2
