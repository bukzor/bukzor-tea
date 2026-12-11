---
term: use
formal: [use, names, lookups, CHOICE_IS_USE]
checked-at: 2d9d661
cites:
  - measure/claims.md#NAMES
  - measure/claims.md#LOOKUPS
  - measure/formalization.md#CHOICE_IS_USE
---

# Use

A reference from one piece of code to something defined elsewhere: a call,
a name, a field of another class. The reader must follow it, and the code
says where to. In the candidate theory a choice passed at a call, such as
`floor=True`, also counts as a use.
