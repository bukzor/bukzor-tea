# The `Tea` library: a TEA program and its loop on `Machine`

> [!DRAFT] agent-authored 2026-12-02, vetoable. The work is assigned by the
> coordinator's plan,
> `63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md`; this file is
> how the kernel session carries its share out.

The spec is `/spec/README.md` (repo root). The design is the kernel session's
review,
`63c3c3e:docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md`.
`Tea` is a second library in this Lake package. It imports `Mealy.Machine` and
`Mealy.MachineLaws` and nothing else of the kernel: its programs have host
types, so nothing finite applies.

- [x] [ports, a program, and both examples](tea.kb/2026-12-02-001-ports-program.md)
- [x] [the loop's `step`, with both hand-written traces reproduced](tea.kb/2026-12-02-002-loop-step.md)
- [x] [the loop's invariants, and congruence](tea.kb/2026-12-02-003-loop-laws.md)
- [x] [`Data`, the exporter, and generated traces](tea.kb/2026-12-02-004-trace-exporter.md)
