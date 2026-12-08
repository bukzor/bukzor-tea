--- # workaround: anthropics/claude-code#13003
triggers:
    - when: writing or amending
      read: Skill(llm-design-kb)
---

# design -- where a new file goes

One claim per file, under the rung whose question it answers
(`../design.md`). The rung's own `.md` defines it.

- A rule that decided, or would decide, more than one choice ->
  `principles/`. Its `why:` names the goals or principles above it.
- One decision that a principle forced -> `architecture/`, its `why:`
  naming the principle. What should be and is not yet takes `todo: true`.
- A rule for how the design is worked on -> `method/`.
- A goal of the owner's that the repository's ledger
  (`/docs/dev/claims.kb/generalized-mvc.md`) already holds is never refiled
  here: `owner-goals/` gains a pointer to it, and `why:` names the pointer.
- The owner's words appear only as `> [!@bukzor] <session> line <n>`
  quotes; an agent's rule is `standing: agent` under a `> [!DRAFT]`.

Not here: what the library is (the code, `/python/README.md`, `/spec/`),
a decision that rests on no principle (`/python/.claude/rationalize.md`,
"Vetoable, not waiting"), and work to schedule (`/python/.claude/todo.md`).
