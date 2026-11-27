# The spec's claim ledger

A claim ledger in the form of `Skill(llm-claims-kb)`. Load that skill
before writing here. What the ledger is, its theories and its vocabulary
are in `../claims.md`. This file says only where a new file goes.

- A fact a spike reproduces goes in `findings.kb/`.
- A question with two or more contending answers goes in
  `decisions.kb/`, with its candidates in a sub-collection.
- A single proposed edit to `SPEC.md` that needs no ruling on a decision
  goes in `spec-amendments.kb/`. An edit that depends on a decision goes
  in the candidate that would cause it.
- A user input that bears on several decisions, and belongs to no one of
  them, is a claim directly here, quoting the user sensatim.

Not here: the spike evidence itself (it stays in `spikes/<slug>/`), the
spec (`../SPEC.md`), and work units (`../design-space-exploration.kb/`).

## Rules for every file

- Standing is in frontmatter, and the body's voice matches it. The user's
  words appear only as `> [!@bukzor]` quotes. An agent's recommendation is
  `standing: agent`, and its body states the claim in its first
  paragraph, then carries a `> [!DRAFT]` callout naming the author and
  date. The first paragraph is what `llm-claims-kb-flatten` shows.
- A claim states its point and links to its evidence: the README section
  by a reference-style link, the claims it rests on by `why:`. It does
  not copy a README's tables, error texts or code.
- Write for a reader who knows the spec but has never seen a spike. A
  term the spikes coined is either one of `../claims.md`'s vocabulary or
  explained where it is used.
- A label-shaped token that is not a claim label (a spec clause such as
  `F8`, or an acronym) goes in `../claims.md`'s `non-claim-tokens:`.
