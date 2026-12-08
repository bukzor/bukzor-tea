---
label: DESIGN
standing: agent
ontology:
  - mission
  - goals
  - principles
  - architecture
  - method
  - owner-goals
non-claim-tokens:
  - TODO
  - RUN_TERM
  - PLACES
  - DRAFT
  - README
  - CLAUDE
  - MVC
  - TEA
  - HTTP
  - CHOICES_REPORTED
  - PAIR_AND_PARALLEL
stale-when: a design choice in `python/` is argued from a rule that no claim here states, or a principle here has decided nothing since it was written
---

# The Python's design principles, as a ledger

Why `python/` and `spec/` are shaped as they are: the rules the design was
decided by, what motivates each, and what each decided. A claim ledger
(`Skill(llm-claims-kb)`), one claim per file. Argue with a claim by editing
its file.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable: the
> rungs, and every claim's wording. Derived from what the owner typed to
> the session `a6eaef15` from 2026-12-05 to 2026-12-08, read from its
> transcript with `Skill(claude-code-archeology)`, and from
> `/python/.claude/rationalize.md`. The owner's words are quoted where they
> rule; a quote's address is `<session> line <line of the transcript>`.

| Rung | The question it answers |
|---|---|
| `mission` | What problem are we solving? Who benefits? |
| `goals` | How do we accomplish the mission? |
| `principles` | By what rules is a design choice made, so that it serves the goals? |
| `architecture` | What did the principles decide? |
| `method` | How is the design worked on, so that the goals are met and known to be? |
| `owner-goals` (auxiliary) | What does this record assume, and not argue? |

The default rungs `requirements`, `components` and `deliverables` are
dropped: the acceptance criteria are in the plan
(`/python/.claude/rationalize.md`), and the components are the code.
`principles` is added between goals and architecture, since it is the rung
this project argues on.

Tracing up from a claim is its `why:`. Tracing down is what cites it. The
owner's goals live in the repository's ledger,
`/docs/dev/claims.kb/generalized-mvc.md`, a one-file ledger; the auxiliary
theory `owner-goals` holds one pointer per claim of it that is cited here.

## Scans

Run from `python/`.

```bash
grep -rH '^standing:' docs/dev/claims.kb/     # who signed what
grep -rl '^todo: true' docs/dev/claims.kb/    # what should be, and is not yet
llm-claims-kb-flatten docs/dev/claims.kb/design   # the whole ledger as one text
```
