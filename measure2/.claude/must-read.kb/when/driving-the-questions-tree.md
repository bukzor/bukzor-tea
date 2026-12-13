# When driving the questions tree

> [!DRAFT] agent-authored 2026-12-13, 821bd063, vetoable.

The driver launches one role run at a time on `questions/`, records it, and
commits it. It does no role's work itself: a record the driver wrote would
rest on nobody's bounded, checked run. Every command runs from `measure2/`.

## Each turn of the loop

1. `uv run ratchet spend`. Exit 1 means the limit is spent (or absent):
   launch nothing, and ask the owner.
2. `claude-usage-rate --since "$WHEN"`, with `WHEN` the `date -Is` of your
   first launch this session. Before that launch, run plain
   `claude-usage-rate` instead, only to log the reading the pace is
   measured from, and skip the gate. Skip it too while the `since` the
   output prints is under 30 minutes old: readings step by 0.1%, so one
   step over a few minutes projects thousands of percent. If any
   `projected at reset:` line is over 100%, launch nothing, and ask the
   owner. The weekly allowance is shared
   with every other session; the whole-week pace is theirs too, so it is
   not yours to gate on.
3. `uv run ratchet next`. Take the first line; none means nothing is ready,
   so report that to the owner and stop.
4. `STARTED=$(date -Is)`, then launch the Agent tool with `subagent_type`
   `task-` plus the line's `role` (`task-propose`, `task-work` or
   `task-accept`, from `.claude/agents/`) and a one-line prompt naming the directory only:
   `Your directory: <path>`, the line's `path` as printed. Give the run
   nothing else: its view is fixed by its definition, and anything you add
   is a given nobody named.
5. From the launch result take the `agentId:`; from the completion notice's
   `<usage>` take `subagent_tokens` and `duration_ms` (minutes is
   `duration_ms / 60000`). Then
   `uv run ratchet record-run <path> --role <role> --agent <agentId> --started "$STARTED" --minutes <M> --tokens <N>`.
6. `uv run ratchet lint`. An error stays: records are never edited, so
   report it to the owner and go on.
7. Commit the run's directory: `git add <path>` and
   `git commit-files <path> -- -m "questions: <role> <path>"`.
   Every git command names its paths; other sessions share the index.
8. `uv run tripwires questions/tripwires.yaml`. A fired row is a question
   for the owner, with the row's output; go on driving, and build no
   upgrade.

## What goes to the owner

A spent limit, an allowance projected over, a lint error, a fired tripwire:
each is asked, never acted on. Raising the limit, granting an upgrade or
fixing a record is the owner's to rule, on the record. Write the question
with the command output that raised it; alert per the repository's
`blocked-on-the-owner` occasion only when nothing can go on.
