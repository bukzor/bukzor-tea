# Units: a sitting's work, launched by `uv run unit`

[!DRAFT] agent-authored 2026-12-16, unit protocol-follows-the-launch, vetoable.

One directory per unit, `units/YYYY-MM-DD-slug/`. It holds `brief.md`
(the sitting's; the launch commits it first and puts it back if the worker
changes it), then what the worker leaves: `report.md`, and
`changes.patch` if it changed files outside the directory. `message.md`
is a later instruction, for `--resume`. Launching, the printed line and
the options: `uv run unit --help`, `deliverables/launch.md`.

## Writing a brief

The worker is `claude -p --agent unit` in the box (`bin/boxed`'s header,
`packages/launch/src/launch/unit.py`). A brief must not assume what it
cannot do:

- It sees measure2 at its real path, writable, but only the unit's
  directory persists. Other writes become `changes.patch`, kept only
  under the `--keep-changes` paths the launch was given, and only if the
  suite passes; say which paths the work lands in.
- It sees the repository's history read-only, not the repository root's
  other files, and never `measure/`. What `--hide` names is empty to it.
- It has no sub-agent tool, and cannot push, stash or commit: the launch
  commits.
- Its minutes, dollars and model are the launch's; the brief does not
  set them. It starts no model run of its own.
- The network is open and the login is readable (`overview.md`, section 3).
- A brief names its required reading, and where an interface it asks for
  is to be documented (old E1, E5).
- A brief asks for what the unit left on the machine outside the
  repository, if anything (files in `/tmp`, processes, caches), since the
  launch sees none of it.

Where the plan and the worker's judgment differ, the worker says so in
`report.md` and follows the plan unless it cannot work (old E4;
`.claude/agents/unit.md` asks only for departures).
