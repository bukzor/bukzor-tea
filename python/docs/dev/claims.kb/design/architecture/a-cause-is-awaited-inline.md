---
label: INLINE_AWAIT
standing: user
todo: true
why:
  - ../principles/what-churns-is-deferred.md
  - a-cause-only-causes.md
---

# A cause whose result is needed within the turn has a fast path

A program can cause an event and be given its result within the same
turn.

> [!@bukzor] a6eaef15 line 2693: "I do want to *eventually* support a
> fast-path for events that can be caused then "awaited inline", as it were.
> But it seems to be causing problems to try to put it in now, so let's just
> save it as a future improvement."

> [!@bukzor] a6eaef15 line 735: "To me this smells a lot like the inline `await`
> that's been invented so many times recently."

What went wrong the first time, as `Read`:
`/python/.claude/rationalize.kb/2026-12-06-030-two-endpoints-probed.md`.
