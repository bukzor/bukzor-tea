--- # workaround: anthropics/claude-code#13003
triggers:
    - when: you drive the questions tree, launching role runs on `questions/`
      read: .claude/must-read.kb/when/driving-the-questions-tree.md
---

# measure2/

> [!@bukzor] 2026-12-13, c51a23e7: "we'll keep it under measure2/ the
> home for the re-attempt at measure/"; of `measure/`: "use what's here
> as evidence of intent and inspiration but do not fit to it. It's
> largely failed."

The re-attempt is worked by the process in
`problem-solving-process.kb/`: start at its `design.md`, "Re-entry".
It is carried out on `questions/` by the task agents in `.claude/agents/`,
launched one at a time by `ratchet drive`. ([!DRAFT] agent-authored
2026-12-13, 821bd063, vetoable.)

A change to the process (a role's definition, `questions/CLAUDE.md`, a
schema, `ratchet`) is tried with `uv run cases`, not by driving a tree;
`uv run cases --help` says what it runs. ([!DRAFT] agent-authored
2026-12-13, process-cases unit 000, vetoable.)
