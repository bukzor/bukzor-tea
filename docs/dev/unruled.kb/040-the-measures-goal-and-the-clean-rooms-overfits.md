# The measure's goal, and the clean room's candidate overfits

> [!DRAFT] agent-authored 2026-12-12 by the coordinator. Vetoable.

**Open:** `~/claude/blind/clean-room-design-2026-12-12/compare.md`: its
headline, then "For the owner, in order of leverage", whose four items are
these. **Talk it through with:** `clean-room-design`, which holds both designs
(it has exited; `cd ~/claude/blind/clean-room-design-2026-12-12 && claude -c`).

1. **The goal.** In the clean room you ruled: "the goal's name moves from
   'simple' to **lower cost of change**" (its `goals.md`). The measure here is
   built on your GEOMETRIC "simpler" (2026-12-07, `measure/simpler.md`) and
   on the stance this file used to ask about ("simpler is how code reads as
   it stands; ease of change checkable now counts"). Does the new name replace
   "simpler" as this measure's goal? The headline argues they agree once cost
   of change is taken over every possible change, which needs no forecast.
2. Candidate overfit 2: the whole-codebase premise.
3. Candidate overfit 1: entropy and widths.
4. Candidate overfit 4: excluding tests.

**Answered 2026-12-12**, to `clean-room-design`, which writes them here at
the owner's request. The owner's words are quoted; the rest is that
session's.

1. Yes: "lower cost of change" replaces "simpler" as this measure's goal.
   (The owner: "yes: 1, 2".)
2. Yes: drop the whole-codebase premise. Callers are always presumed
   unknown.
3. > [!@bukzor] 2026-12-12: "the 'thin waist' was an offhand comment and I
   > fear it's been vastly overfit. system should do what's best, rather.
   > I do like the entropy measures, but they should be eliminated if they
   > don't serve goals."

   So GEOMETRIC's waists are no requirement. Entropy measures stay only
   where they serve the goal. The clean room's `compare.md` (item 1,
   amended) finds that today they change no verdict.
4. Yes: "read tests as both assertion and harness".

**If you say nothing:** the measure keeps "simpler" and goes on as it is; the
clean room's goals and design stay in its own directory.

**Recorded in:** your rulings on 1, with the rest of `goals.md`'s, in
`measure/CLAUDE.md`; 2 to 4 in `measure/simpler.md`.
