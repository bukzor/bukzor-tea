---
label: DESIGN
standing: agent
ontology:
  - mission
  - goals
  - requirements
  - architecture
  - background
  - question
  - answer
  - given
  - check
  - result
  - owner
  - surrogate
non-claim-tokens:
  - DAG
stale-when: a system built from this ledger cites none of its requirements, or a requirement names how it is met
---

# The problem-solving process -- the design, as a ledger

What a process for working big, vague problems must be, and why. It is
written for the session that turns it into systems: the requirements
are what those systems are held to, and `architecture` holds only the
owner's rulings on form and the questions left open. Kept as a claim
ledger (`Skill(llm-claims-kb)`): one claim per file, label and standing
in frontmatter. `standing: user` is the owner's ruling, quoted in the
body; `standing: agent` is the devising session's inference, vetoable.

Words every rung uses:

- A **question** is a problem or sub-problem as stated. An **answer** is
  one proposed solution to it.
- A **given** is something an answer rests on and does not itself show.
- A **check** is what shows an answer follows from its givens. A
  **result** is what an answer delivers.
- The **owner** is the person the work is for. The **surrogate** is the
  agent that stands for them.

| Rung | The question it answers |
|---|---|
| `mission` | What problem are we solving, and who benefits? |
| `goals` | How do we accomplish the mission? |
| `requirements` | How do we validate that the goals are achieved? |
| `architecture` | How do we satisfy the requirements? |

`background` is beside the rungs: evidence the design assumes and does
not argue.

## Scans

```bash
grep -rH '^standing:' design.kb/     # who signed what
grep -rl '^holder:' design.kb/       # open, with an answer held meanwhile
```

> [!DRAFT] c51a23e7, vetoable
>
> The rung set drops `components` and `deliverables`: the owner asked
> for requirements, with implementation left to a later session.

## Re-entry

For an agent with no memory of the session that wrote this
(`c51a23e7`, 2026-12-13, where the full argument can be re-read):

1. This file, for the words.
2. `design.kb/mission.md` and `design.kb/goals.kb/`: what the owner asked.
3. `design.kb/requirements.kb/`: what any system built from this is
   held to.
4. `design.kb/architecture.kb/`: the form ruled so far, the questions
   left open (`grep -rl '^standing: open'`), and the ideas that lost
   (`grep -rl '^verdict:'`).
5. `measure2/process-cases.md`: the work in flight.
6. `design.kb/architecture.kb/the-cut-into-deliverables.md`: the five
   parts the process is delivered and tried in (2026-12-15).

The claims carrying `verdict:` are load-bearing. Each is an idea that
was held and then lost, with its ground; skipping them is how it gets
proposed again.

Owed outside this ledger, as of 1ff46731: the coordinator
(`generalized-mvc-boss`) was not live and has not been told of
`measure2/`, which has no row in the root `CLAUDE.md` table of paths.
