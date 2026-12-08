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