# Decisions

One decision per `<slug>.md`, its candidates in `<slug>.kb/`, and a
one-line `<slug>.jsonschema.yaml` binding the claim schema to them. What
a decision is, and how a ruling is applied: `../decisions.md`.

- Belongs: a question about the library's design with two or more
  contending answers, open or ruled.
- Does not belong: a question with one live answer (a spec amendment,
  `../spec-amendments.kb/`), a fact (`../findings.kb/`), or a choice that
  belongs to one adapter's design rather than the core's (it goes in the
  body of the candidate that creates the adapter).

## The decision file

Frontmatter: `label` naming what is decided, `standing: open` until
ruled, and `why:` naming the decisions it depends on and the user inputs
that bear on it.

Body, in this order:

1. The question in one sentence, then the spec clause it comes from, if
   any.
2. What the candidates differ on, as a short comparison. This is the one
   place a table is welcome, because it is the decision's own synthesis
   and copies no README.
3. The recommendation, in a `> [!DRAFT]` callout, or what evidence would
   produce one.
4. `## Ruling`, empty, for the user.

## A candidate file

Frontmatter: `label` (the decision's label plus a suffix), `standing`
(`agent` for the front-runner, otherwise `open`), and `why:` naming the
findings it rests on.

Body: the answer stated as if adopted, then (front-runner only) its
`> [!DRAFT]` callout, then what it costs, then what it would change in
`SPEC.md` if chosen. Those changes live here, not in
`../spec-amendments.kb/`, because they hold only if this candidate wins.
