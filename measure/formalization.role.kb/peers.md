# Peers

Sessions are found with ListAgents and messaged by name. A message is a
pointer, a conflict or a hand-off, with its content in a file; one per peer
per checkpoint; no reply in prose to one received
(`~/.claude/must-read.kb/`, the peer-message entries).

- `generalized-mvc-boss`, the coordinator. Owns the repository's `CLAUDE.md`
  and the table of paths. An instruction to another agent, where this role
  would decide, goes to it. A proposal the other agent decides on is a
  pointer, and goes to that agent directly (its correction, 2026-12-10).
- `design-scorer`. Owns the rest of `measure/`: the scorer, `claims.md`,
  `simpler.md`, `README.md`, the judged pairs. Its ledgers cite 22 labels of
  `formalization.md`; it asked for a pointer naming old and new at each
  rename or retraction, and said that retracting FIXED_PRICE_KEEPS_MOVES or
  EMPTYING_MOVE_IS_MERGE reopens its FIXED_BUNDLE_PRICE. It has pointers to
  FOUNDATION (9c8f86e) and PRICE_CONE (79f0e34). On 2026-12-11 the cone was
  restated over the 55, THRESHOLDS_OPEN renamed THRESHOLDS_DECIDED and
  CASE_AND_TRACED_NEEDED renamed FOUR_NEEDED; it and `measure-explainer`,
  which cites them, have a pointer.
- `python-rationalize`. Owns `python/` and `spec/`. It has a pointer to the
  MOVE_LIFT change, and has since renamed FORMAL_AND_FAST to
  MANY_PRESENTATIONS (ea08cf9).
- `design-scorer-lean` and `python-reader` are retired; this role holds what
  was theirs.
