---
label: NESTED_SPAWN
standing: user
why:
  - what-starts-the-work.md
authority:
  address: "25182370"
  words: "It's allowed, if you ask me. If you're asking about capability, that's a desired capability, certainly."
  about: whether a sub-agent may start sub-agents, and whether the capability is wanted
---

# A sub-agent may start sub-agents, and the harness lets one

Permitted, and a capability the owner wants. The harness lets a
sub-agent whose definition lists the `Agent` tool use it.

> [!@bukzor] 2026-12-15, 25182370, answering whether a sub-agent may
> start sub-agents here
>
> It's allowed, if you ask me. If you're asking about capability,
> that's a desired capability, certainly.

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the owner
> did not claim to know whether the capability exists and asked for a
> probe. The probe, one test as this claim's question asked: a
> `mechanical` sub-agent
> (haiku) launched by `assistant-to-the-fable` (session 2ece389f) had an
> `Agent` tool, spawned a sub-agent of its own, and got its reply,
> "nested ok".
>
> Its limit: the probe ran from the assistant's session, not from
> `sitting-psp-design` and not through `bin/boxed`. The `task-*` roles
> (`measure2/.claude/agents/`) list no `Agent` tool, and neither do
> `Explore` and `Plan`, so those cannot start sub-agents by their
> definitions; the sittings list all tools.

For the process's `task-*` roles the owner holds a working stipulation
that goes the other way, so that the tree is used:
`task-roles-and-the-agent-tool.md`.

`DRIVER` keeps its held answer, so that no worker need start another;
the permission and the capability make it a choice, not a necessity.
