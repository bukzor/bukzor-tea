---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last block especially
  - python/.claude/rationalize.kb/2026-12-06-032-fifth-review.md # findings 1, 2, 4, 5; Open Questions; the folds "trigger" and "Started"
  - trash/032/sampler/ # the probe; it predates unit 033
  - python/.claude/rationalize.kb/2026-12-06-033-held-is-one-rule.md # its Final report: one pump case pins `Time(0)` before `Started()`, which this unit changes
  - python/tea/host.py
  - python/tea/pump.py
  - python/tea/clock.py
  - python/tea/testing.py
  - spec/README.md
---

# The host does the sampling

**Parent:** [the plan](../rationalize.md) (thirty-fourth)

## Problem Statement

Unit 031 put the trigger for a dense source's readings in "the performer of
`Hold`", which in the Python is one method of the test driver. The fifth
review showed the cost: `Started` and every performer's result bypass it, so
a `Sampled` taken at a result gives a stale reading; a program's messages
depend on how its events were batched; three statements in the spec are
false; and every arena would rewrite the scan and have to know `Sampled`'s
fields.

The owner's analogy: the settings are declarative and "the engine implements
such things 'in hardware'". The engine is the host: every event passes its
one `give`. The review's probe (`trash/032/sampler/`) puts the sampling
there, with each dense source handed to the host as a function that reads
it.

The owner's rulings, 2026-12-06:

- A reader as a second kind of module beside the performer: "yes."
- The host reads each dense source before every event: "Sure. I wonder how
  much work it would take to get these to be lazily evaluated, called upon
  need. But if it's going to cause complication and churn, save it for
  later."

So: a host is made of performers and readers. A reader is a dense source's
module: asked, it gives that source's present reading at once. Before every
event that passes `give`, the host gives a reading of each dense source it
has a reader for, whoever holds what. The host knows nothing of any kind of
subscription. Say in the reader's docstring and the spec why it is a kind of
its own: its answer is needed at once, and no performer's is.

**Amended 2026-12-06 23:20, while you run.** The owner, after ruling "yes"
to a reader: "tell me: how come a reader isn't a 'performer of a read' ?" The
coordinator's answer: it can be, and the recommendation the owner ruled on
was wrong. The claim "a reader cannot fold" was true when the pump needed a
reading within an event's turn and popped it back off the queue's tail. Here
the host needs it at give time, before the event is appended, and a
performer that gives before it returns puts the reading in the queue ahead
of the event, as an event that takes its own turn. The owner earlier, of the
same idea: "What's wrong with 'a call disguised as a cause'? The intent is
to cause a call."

So, in place of the paragraph above that begins "So: a host is made of
performers and readers":

- Prefer: one kind of module. Before every event that passes `give`, the
  host causes a reading of each dense source, and that source's module is a
  performer of that cause. What separates it from other performers is one
  clause of contract, not a kind: it gives its reading before it returns.
  State the clause in the cause's docstring and the spec, and have the host
  check it where it performs the cause (a reading was given), popping
  nothing.
- How the host knows which sources to read is yours to settle, without the
  host naming any source or knowing any kind of subscription: say what you
  chose and what it costs an arena's author.
- Fall back to a reader as a kind of its own (the owner's "yes" covers it)
  only if something beyond that one clause separates them. If so, say
  exactly what, under Decisions, with the case that shows it.

Do not build lazy reading. In your Final report, say in a few lines what it
would take and where the complication is, in two grades: reading only the
dense sources a held subscription names (the thinning the lemma licenses),
and reading only when a machine needs the value (which looks like the cause
awaited within the turn that the owner has already put off). If the first
grade is a few lines with no new knowledge in the host, say so, and still do
not build it: the owner decides from your account.

What `Hold` carries (the subscriptions, since 031, so that settings reach
the host) may now have no reader. Give it what its performers use and no
more.

Then: `Started` passes `give` like any event, so its exception and the
clock's start reading go, and pump rule 3's order is either tested or no
longer needed; the spec's three false statements are made true; the test
world's scan goes.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
