# Frozen records of units launched the old way

[!DRAFT] agent-authored 2026-12-16, unit protocol-follows-the-launch, vetoable.

Each file here is one sub-agent's unit of work toward `../driver-script.md`,
launched by the Agent tool under the old handoff protocol: the brief, then
the agent's record and report. They are frozen. Do not add files here and
do not edit these.

Units go in `units/NAME/brief.md` now, `NAME` as `YYYY-MM-DD-slug`, launched
by `uv run unit units/NAME ...` (`deliverables/launch.md`; `units/CLAUDE.md`).
Read the line it prints, then `units/NAME/report.md` and `git show`. The
launch holds the old protocol's rules but those below; the report is the end
of `process-trust.kb/2026-12-16-030-one-launch-for-every-worker.md`, "The
protocol, line by line", and `.claude/agents/unit.md` is what the worker is
told.

Kept as words:

- The brief's required reading is the brief's: it names the files, paths
  relative to `measure2/` unless they start with `/` or `~` (old E1).
- An interface a unit produces is documented where it is defined
  (docstrings, types, schema), not restated in its report (old E5).
- Before the unit's work is kept, black and basedpyright on the files it
  changed are clean: the launch runs the suite only (old E8, in part).
- The memory layer is RAM: a unit that writes a great deal outside its
  directory spends the machine's memory, though not its disk (old E11, in
  part).

The `trash/` rule of 2026-12-16 (a unit removes what it put there) is
replaced by the launch: scratch outside the unit's directory is forgotten
when the box ends. The owner, 2026-12-16, of the incident behind it: "this
is happening because usage under trash/ is getting out of control ... we
need this to stop happening."
