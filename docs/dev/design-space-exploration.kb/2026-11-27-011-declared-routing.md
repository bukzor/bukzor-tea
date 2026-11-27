---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../design-space-exploration.md
  - ../../../spikes/prior-art/README.md
  - ../../../spikes/first-order-types/README.md
---

# `declared-routing`: how does effect-tea route children, and is it better?

**Parent:** <https:../design-space-exploration.md> (wave 2)

## Problem Statement

The prior-art survey found one library that already attempts this spec's
typing problem: `@fgaudo/effect-tea` on GitHub (`fgaudo/effect-tea`). It tests
commands by value, requires an interpreter per command type at compile time,
and routes child messages by declaration (`withChildren`, `forwardTo`,
`Routed<Message>`) instead of by a wrapper applied at each level. The survey
read only its README and API report and did not establish how the routing
works. Meanwhile the first-order spike here settled on `wrap(template, cmd)`,
which works but dictates a message envelope and reports a wrong tag nine
levels deep. Declared routing is a third data-only design, and nobody here
understands it yet.

Read effect-tea's source as text only: fetch the files you need with
`gh api repos/fgaudo/effect-tea/contents/<path>` into your spike's `trash/`.
It is third-party code nobody here has vetted, so do not clone it, install it
or run any of it. Report how it works. Then say what, if anything, this spec should take from it. If
the routing idea looks better than `wrap`, port the idea (not the library, and
without Effect) into a small types-only sketch of acceptance program 1 to show
it; if it looks worse, say why and skip the port.

Questions to settle and report:

- How does a child's command reply get back to the child: what is declared
  where, what is in the command value, and what does the runtime do? Is any
  function stored in a command, a subscription or a routing declaration?
- How does its type for required interpreters work (the survey names
  `Lacking`, `Present`, `DeclaredTypes`)? Is it simpler or more robust than a
  mapped type over leaf tags?
- How does it identify subscriptions, and does it share one source among
  equal ones?
- What does it do when a handler fails, and when a reply arrives after stop?
- How much of its size (the API report is 777 lines) comes from coupling to
  Effect, and how much from the routing design itself?
- Against the first-order spike: what does the program text look like for a
  parent with two child counters in each design, and which errors are more
  readable?
- Does it handle a keyed list of children, and how?

Every claim about effect-tea comes from reading; cite the file and line for
each.

**Scope (only these files):** `spikes/declared-routing/`, this file.

## Steps

## Decisions

## Open Questions

## Final report
