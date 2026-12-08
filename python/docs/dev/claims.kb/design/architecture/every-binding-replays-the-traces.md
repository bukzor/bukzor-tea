---
label: BINDINGS_REPLAY
standing: agent
todo: true
why:
  - ../owner-goals/specced.md
  - ../owner-goals/portable.md
  - a-monitor-is-placed-explicitly.md
---

# Every binding replays the traces under `spec/`

The traces under `spec/` are written by the Python, and each other
binding replays them and names each call it does not reproduce.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

Today only the Python does. The TypeScript binding was broken by the trace
format's changes and is nobody's until a handoff lists it (`/CLAUDE.md`).

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize` unit 067, vetoable.

Each trace is of a monitor of a program's run (`Running(program)`), so a
binding is checked when it implements the run, the wire and replay: replayed
against its run, a trace names each record it does not reproduce. No pump or
host is implemented to be checked, and none is checked: no trace records what
a pump performs, or which events a host gives together.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize` unit 068,
> vetoable.

In the Python's packages: a binding ports `tea/core/` (the run) and
`tea/record/` (the monitor, the wire and replay), and is checked by them;
`tea/host/` is the part no trace checks.
