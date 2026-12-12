# When is the monitor's strict form worth building?

> [!DRAFT] agent-authored 2026-12-12 by the coordinator. Vetoable.

**Open:** `/layering/monitor.md`, candidate A′. **Talk it through with:**
`python-rationalize`, which has waited on this since 2026-12-10 and
recommends A′.

You made the strict form your plan of record (`/layering/policy.md`,
DATA_READ_TWICE): `Monitor` stays a no-op marker where a program is composed,
and whoever makes the run reads the markers into a strict machine whose
output is the run's outputs and the records made. Whether to build it now,
and with A′'s placement of the records, is yours.

**If you say nothing:** it stays unbuilt. A monitor keeps writing, inside
`monitoring(...)`, to the sink a ContextVar names (`python/tea/record/monitor.py`,
SINKS; `/layering/monitor.md`, candidate C).

**Recorded in:** `python/.claude/rationalize.md`.
