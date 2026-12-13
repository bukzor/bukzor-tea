---
label: PARTY_KINDS
standing: user
authority:
  address: "821bd063"
  words: "prefix your one-shot roles with \"task-\", which gives room for new \"sitting-\" and \"program-\" roles"
  about: naming the agents and programs that carry the process out, after the first pass
why:
  - ../requirements.kb/no-standing-workers.md
  - ../requirements.kb/bounded-work.md
  - standing-roles.md
---

# A party to the process is a task, a sitting or a program

> [!@bukzor] 821bd063
>
> Let's do this, prefix your one-shot roles with "task-", which gives
> room for new "sitting-" and "program-" roles.

> [!DRAFT] agent-authored 2026-12-13, 821bd063, vetoable: the three
> definitions below.

- A task is one bounded run by a fresh agent, with a fixed view and one
  kind of record to write: `task-propose`, `task-work`, `task-accept`
  (`measure2/.claude/agents/`). It is launched, never chatted with.
- A sitting is a session a person is in, convened for an occasion and
  ended when the occasion is met. It holds no work in its own context
  that the record lacks. `sitting-psp-manager` works the problem with
  the owner: poses questions, answers theirs, handles what stopped the
  driver. `sitting-psp-design` works the process: changes it where a
  pass showed a gap. Each starts with `claude --agent <name>` from
  `measure2/`.
- A program is code with no judgment. None exists yet.

The kind goes in the name, so a party's name says how much continuity
and judgment it is trusted with. No kind is a standing session: that
form lost (`standing-roles.md`), on the ground in
`../requirements.kb/no-standing-workers.md`.
