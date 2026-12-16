# The handoff protocol follows the launch

measure2 is two directories up (`../..`); paths below are relative to it.

## Why

Units of a sitting's work are now launched boxed, by `uv run unit DIR`
(`deliverables/launch.md`; the report at the end of
`process-trust.kb/2026-12-16-030-one-launch-for-every-worker.md`,
"The protocol, line by line"). The launch holds twelve of the old
protocol's fifteen rules. The words still say all fifteen, and still tell
a sitting to hand work to sub-agents by the Agent tool. Words that a
mechanism already holds are cost with no benefit, and the owner asked
(2026-12-16) not to lean on instruction where a mechanism can hold it:
"I'd like to not lean that hard on \"instruction\", if we can help it."

## Do

1. `driver-script.kb/CLAUDE.md`: this directory's files are frozen records
   of units launched the old way. Rewrite the file so that it says so in a
   few lines, says where units go now (`units/NAME/brief.md`, launched by
   `uv run unit`, read by its printed line, `report.md` and `git show`),
   and keeps as words only what the report's table marks "Words" or "In
   part" and `.claude/agents/unit.md` does not already say. Remove the
   rest, the `trash/` rule of 2026-12-16 included: say in one line that
   the launch replaced it. Keep the two owner quotations that are in the
   file, each with its date.
2. `units/CLAUDE.md` (new, short): what a unit directory holds, how a
   brief is written (what a worker cannot see or do in the box that a
   brief might wrongly assume: read the box's header in `bin/boxed` and
   `packages/launch/src/launch/unit.py`), and the three things the report
   says stay as words (E1, E4, E5) only where `unit.md` lacks them. A
   brief also asks for what the unit left on the machine outside the
   repository, if anything; say so.
3. `.claude/agents/sitting-psp-design.md`: in "What you do", the bullet
   that begins "Hand every unit of work to a sub-agent": change only what
   is needed so that it sends units through `uv run unit` (briefs in
   `units/`), and keeps the Agent tool for what the box cannot do (work
   outside `measure2/`, such as the sessions entry). Leave the rest of the
   file as it is.
4. `overview.md`: bring its status and policies in line with the launch
   as built (the package list has `launch`; a unit is a run; the interim
   `trash/` rule is gone). Change no other section.

New normative text is marked `[!DRAFT] agent-authored 2026-12-16, unit
protocol-follows-the-launch, vetoable`. Add no rule that is not derived
from one of the files named here; where you would, write it under
"Not done" in your report instead.

## Kept

`driver-script.kb/CLAUDE.md`, `units/CLAUDE.md`,
`.claude/agents/sitting-psp-design.md`, `overview.md`.

## Report

In `report.md`: each rule of the old file and where it went (held by the
launch, kept as words where, or dropped and why); anything in the four
files you found false and left.
