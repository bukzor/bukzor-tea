---
managed-by: Skill(llm-subtask)
status: open
---

# An explainer for the owner

> [!DRAFT] agent-authored 2026-12-11 by the session "Cone overview" (now
> `measure-explainer`), at the owner's word, as a brief to the coordinator;
> "Decided" is the coordinator's. Vetoable. Only the quotes are the owner's.

## What the owner asks

> [!@bukzor] 2026-12-11: "write a brief, for boss to schedule. how exactly
> the activity is sent to agents (existing or single-purpose?) is for boss to
> consider. also for boss to consider and decide: to what extent it's
> additional policy for existing agents, versus amended, versus policy for
> new agents. it may (or may not) be that measure-explainer is a
> long-running agent in charge of some part of this".

> [!@bukzor] 2026-12-11: "I feel like what's missing, maybe, is a system
> whereby i can understand what's going on."

> [!@bukzor] 2026-12-11: "i'd like to see an explainer.kb at the top that
> walks through what we know and what we don't, that uses other kbs as
> evidence/supporting material."

> [!@bukzor] 2026-12-11: "I think the occasion for \"me, last\" has arrived
> and what's needed is a higher-level kb that's made for that purpose? where
> that for-me, higher-level representation is supported by formal and/or
> for-agent artifacts. your glossary and questions may be a good
> organization for such".

> [!@bukzor] 2026-12-11, of agents ceasing to report activity, the owner
> reading the diff of the explainer in its place: "that sounds like it could
> be a good savings, but potentially good for the agents as well".

"Me, last" is the owner's ranking of whom the formalization is written for,
quoted in `measure/formalization.role.kb/charter.md`: agents, experts,
formal systems, then "myself -- last, as simplifications of the above". The
owner now says that occasion has come.

## Why, from two days of doing it in chat

The owner asked "Cone overview" some ten times over 10 and 11 December what
was known about the work under `measure/`: what a term meant, whether a
result was a theory or a fit, whether a theory was falsified, whether the
work was nearing its goal. Each answer was rebuilt from the ledger, the plan,
the tests and the commits, and none of it was kept. What that showed:

- Nothing in the tree is written for the owner. Each file serves agents, in
  a ledger's notation.
- Reports to the owner told of activity (counters, pairings, claims
  certified) and left out what was believed and how firmly.
- How well a claim stands is laborious to see: certified by a test, forced
  by the judged pairs, derived and unjudged, or proposed on one example.
- Restating in plain words found faults that the agents' own checks had
  passed: a finding that rested on a pair the ledger itself called a
  miscount, and a page whose two laws were never applied together.

## What it must be

- For the owner. A term the owner has not used is defined before it is used.
- A simplification, held up by what exists. Each statement points at what
  makes it true (a ledger's claim, a test, a judged pair, a unit) and
  restates none of it, so the explainer cannot fork from its sources.
- It says how each answer stands, and what would change it.
- It stays true. Each answer names the commit it was checked against, and
  something mechanical fails when a claim it cites is retracted or gone, as
  `recertify` does for a test.
- It replaces something: reports of activity to the owner, whose diff of the
  explainer takes their place (Decided, below).
- It is no score. A commit that moves no answer is upkeep, and visibly so;
  an agent counted by answers moved will move answers.

## An organization the owner called possibly good

The writer's to change.

- A glossary: one entry for each term the owner had to ask about, pointing
  at where the formal term lives. `Skill(deformalize)` holds the method.
- Questions, in reading order, one file each: the answer in a few plain
  lines, how it stands, what supports it, what would change it, the commit
  it was checked against. `Skill(llm-discourse-graph)` has questions and
  definitions collections with schemas; its claims and deductions
  collections would restate the ledgers, so leave them out.
- A few standings, defined once: settled, supported, proposed, open,
  withdrawn.
- A first set for `measure/`, the questions the owner in fact asked: what
  simpler means here; whether that is a theory or a fit; what the 43 judged
  pairs establish; when each move pays; what the theory cannot say; where it
  parts from the scorer; what is tested next and what each outcome would
  mean; what the work is for and when it is done.

Start from `trash/cone-overview/` (five briefs, two scripts),
`measure/formalization.moves-derived.md` "By one theory" (the one page that
already reads as written for the owner), and the writer's own transcript.

## Decided

The coordinator, 2026-12-11. ([!DRAFT], vetoable.)

- **Who:** `measure-explainer`, long-running, a writer apart from the agents
  whose work it explains. One voice for the owner, and its restating is
  itself a check: both faults above were found that way, by an agent that
  had not made them.
- **Where:** `explainer.*` at the repository's root, the owner's "at the
  top". Its paths, with this entry.
- **What it is as policy:** a licence for the new agent only. The existing
  agents owe nothing new. The writer pulls: `git log` since the commit each
  answer names, and its own check. A fault it finds in another agent's
  record goes to that agent as a pointer, which every agent may already
  send. An agent may point the writer at a commit that moves an answer;
  none must.
- **The check:** in the writer's own paths. Extending `recertify` instead
  (`packages/`, `simple-f11n`'s) is a proposal it points `simple-f11n` at.
- **Scope:** `measure/` first. The Python, the Lean and the TypeScript follow
  once the form is proven, at the coordinator's assignment, and the agent's
  name follows its scope.
- **What it replaces:** nothing yet. Once the owner keeps the first set,
  reports to the owner of what changed under `measure/` become a pointer to
  the explainer's diff, and the coordinator amends `design-scorer`'s and
  `simple-f11n`'s licences to say so.
- **When:** now. Unit 014's packet for the owner is done (`abde0a3`), so
  "what is tested next, and what each outcome would mean" comes early.

## Success Criteria

- [x] The first set of `measure/` questions, each answered as above.
- [x] A glossary entry for each term those answers use that the owner had
      not used.
- [x] A check that fails when a cited claim is retracted or gone.
- [ ] The owner keeps it; the coordinator then amends which reports stop.

## The role is split: a librarian, and an auditor apart

> [!@bukzor] 2026-12-11, to `measure-explainer`: "okay you are hereby
> promoted to explainer-kb-librarian and we'll start (and periodically
> restart) a separate auditor role".

The occasion was advice the owner relayed from another session: "I would
split the explainer's two jobs before they fuse: let a worker maintain
explainer.kb, and keep the audit seat for a session that is periodically
restarted fresh." And: "Pointers to one agent are fine; anything touching
two agents goes through boss."

What follows is the librarian's, [!DRAFT] 2026-12-11, vetoable. The
licence, the row in `/CLAUDE.md` and the auditor's own licence are the
coordinator's.

- The librarian keeps `explainer.*` true of the records: it runs the
  check, reads what changed, and rewrites. It no longer reviews another
  agent's work or writes briefs that direct it. A citation gone stale is
  still pointed out to the record's one agent.
- A judgment of the work enters the explainer only as a citation of a
  record that holds it, the auditor's included.

### Handed to the auditor

- Two judgments still sit in the explainer, each marked as the explainer's
  reading: that the seven-count model is a fit and not a theory
  (`explainer.kb/measure.kb/questions.kb/020-is-it-a-theory-or-a-fit.md`),
  and what no plan yet holds
  (`.../080-what-is-this-for-and-when-is-it-done.md`). They move to the
  auditor's record once it has one, and the explainer then cites it.
- The audit so far is eight briefs in `/trash/cone-overview/` (scratch,
  untracked). Briefs 6 and 7 are done, in
  `2026-12-11-001-A-held-out-test-of-the-amended-rule.md` beside this
  entry, and brief 8, the owner's ruling that only a predicted agreement
  counts as progress, is filed in `/measure/CLAUDE.md`.
- What the librarian would have the auditor know: it steered some of the
  work it then explained, which is the fusion the split ends. An auditor
  starting cold from `/explainer.md` also tests whether the explainer is
  enough to audit from.

## The owner's one overview, and blind to what is held out

> [!@bukzor] 2026-12-12, relayed by the coordinator: "put held-out data in a
> cordoned-off path, where explainer can easily avoid it".

> [!@bukzor] 2026-12-12, to the coordinator, relayed by it: "have you stop
> giving overviews -- that's explainer's job".

What follows is the librarian's, [!DRAFT] 2026-12-12, vetoable.

- The librarian never reads or cites `measure/held-out/`
  (`/measure/CLAUDE.md`, "Held out"). `explainer.check.py` fails on a
  citation there and does not open it.
- When a packet is judged and moves out to `measure/test/examples/`, the
  explainer takes it up from there.
- The explainer is the owner's one overview, so it is brought up to date
  as records land. Nobody announces them (the coordinator, 2026-12-12):
  at the end of each pass the librarian reads
  `git log <its last commit>..origin/main -- measure/ audit.kb/ docs/dev/unruled.kb/`
  and goes round again while it shows anything.

## The owner on the cost-of-change process, 2026-12-12 night

> [!@bukzor] 2026-12-12, about 23:40, to `explainer-kb-librarian`, of the
> harness that takes an agent's tokens as the cost of change, after seeing
> that the pilot's diffs are the same size on both sides of every pair:
> "it's clear to me that this process is bunk, ill-conceived. we'll figure
> out something better tomorrow."

Just before, the owner's own proposal: "i'd ask for the same change on
several implementations then simply measure how much change occurred:
tokens, lines, names". The librarian's cut of
`measure/harness/runs/pilot-1.jsonl` by that measure: 38 of 40 runs give
the same diff size as their repetitions, and no cell differs between its
sides. This is beyond the librarian's paths; the coordinator is pointed
here.
