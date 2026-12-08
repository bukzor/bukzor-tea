---
label: EACH_UNPLACED
standing: open
why:
  - ../principles/a-rule-is-removed-by-a-change-of-presentation.md
  - a-composite-is-a-machine.md
  - a-subscription-is-a-mealy-machine.md
---

# Should `Each` never give a placed event?

Today `Each(C)` gives the events of class `C` in no place, except that
`Each(object)` gives every event, placed ones included (`/spec/README.md`,
"Mealy machines and subscriptions"). Restricting `Each` to events in no
place, always, would remove that exception.

> [!DRAFT] agent-authored 2026-12-08 by the session `python-reader`, at the
> owner's request to it ("please amend the python design claims, with !TODO
> where you present future direction"), and landed here by
> `python-rationalize`; vetoable. The draft:
> `/python/.claude/postbox/from/python-reader/000-change-of-presentation-amendments.md`.

Its cost is the catch-all that sees everything, which the spec calls useful.
A use of that catch-all that nothing else serves keeps the exception; none
found keeps the restriction.
