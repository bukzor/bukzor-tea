# Report: the handoff protocol follows the launch

Edited: `driver-script.kb/CLAUDE.md` (rewritten), `units/CLAUDE.md` (new),
`.claude/agents/sitting-psp-design.md` (one bullet), `overview.md`
(section 2 status, section 4 policies). Nothing run; no tests apply.

## Each rule of the old file

- P1 (brief first): held in part (`unit` needs and commits `brief.md`).
  Naming kept as words: `units/CLAUDE.md`, and `NAME` as `YYYY-MM-DD-slug` in the frozen-records note.
- P2 (steps, final report, commit, reply): held (`unit` commits and prints the line); `report.md` is in `unit.md`. Dropped.
- P3 (later instruction): held (`--resume`, `message.md`); named in `units/CLAUDE.md`.
- E1 (required reading): words; kept in both files.
- E2 (file list, no `measure/`): held. Dropped.
- E3 (no run on `questions/`): writing held; launching a model is in `unit.md`. Dropped.
- E4 (plan vs judgment): words; `unit.md` asks only for departures from the brief, so one line is in `units/CLAUDE.md`.
- E5 (interface documented where defined): words; kept in both files.
- E6 (git by named paths, no stash, no push): held. Dropped.
- E7 (workspace, root files): held. Dropped.
- E8 (pytest, black, basedpyright): suite held; black and basedpyright kept as words (driver-script.kb).
- E9 (no background wait): held. Dropped.
- E10 (scratch in `trash/`, not `/tmp`): held, reversed. Dropped.
- E11 (remove `trash/` content, no clones): held for disk; the RAM point kept as a word line. The `trash/` rule is replaced in one line.
- E12 (brief is the coordinator's): held. Dropped.
- The "a handoff file holds only what has no other home" paragraph: it governed files of the old protocol; dropped.

## Departures

- The brief says to keep two owner quotations in the old file. It holds one
  ("this is happening because usage under trash/ ..."). I found no second, and kept the one with its date.
- "Say where plan and judgment differ" (E4) is in `units/CLAUDE.md` only, as the report allows.
- `units/CLAUDE.md`'s lines on the box (history read-only, no sub-agent tool, no commit, network open) come from the headers of
  `bin/boxed` and `unit.py`. "Cannot commit" is my inference from the read-only `.git`.
- In `overview.md` I changed the Confinement heading's parenthetical and the "every unit of work goes to a sub-agent" bullet (section 4 policies), and
  turned the "In flight" entry into two "Done" bullets. Section 3 and section 6 (fold 1, removal 5) still speak in the future tense of unit 030; I left them as "no other section".

## Found false and left

- `overview.md` section 2 says the suite has 745 passing; `launch.md`'s report says 794. Not touched.
- Section 5 lists "Parties" and "Mechanisms" without `launch`; section 8's table says "unit 030" is to implement. Both are outside the sections named.
- `sitting-psp-design.md` elsewhere (not read in full) may still point at `Skill(subagent-handoffs)`; left as the brief says.

## Not done

- No rule was added. A hook so that `uv run unit` refuses a brief missing a "left on the machine" ask would be a mechanism, not words.
