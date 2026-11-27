---
label: FINDINGS
standing: agent
why:
  - ../claims.md
stale-when: >-
  a spike's code or README changes after its finding was filed; re-run
  the finding's verify command.
---

# Findings: what the spikes showed, each with the command that shows it

A **finding** is one empirical result, certified by a command a reader
can run today. Its `verify:` is that command, and its standing is
`bare`: the command, not a judge, settles it.

> [!DRAFT] agent-authored 2026-11-27, vetoable

A finding says what happened, in which language and under which tool
version where the result could turn on it. It does not say what the spec
should do about it; that is a decision's or an amendment's job, and they
cite the finding.

Some findings are about other libraries, read rather than run. Their
`verify:` fetches the pinned source that was read. A result that was only
recalled, or only seen in a search snippet, is not a finding.

Several findings contradict the plan's hypotheses or each other. A
finding that refutes a hypothesis says so in its first sentence. Where
two spikes disagree, each result is its own finding, and the decision
that depends on them weighs the two.
