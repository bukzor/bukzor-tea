---
label: SUBSCRIPTION_IS_A_MACHINE
standing: user
why:
  - ../principles/kinds-are-counted-and-folded.md
  - ../principles/a-definition-and-a-fast-implementation.md
  - ../principles/wants-are-declared-as-values.md
---

# A subscription is a value whose meaning is a mealy machine

A subscription (`tea.Each`, `tea.Sampled`) is an object of the library's
own, compared by `==`, that says what its holder is given. Formally it is
a mealy machine over events, a state and a step. A program is a tea
machine: that, with a view and subscriptions.

> [!@bukzor] a6eaef15 line 1632, to ""Every subscription is a small machine"
> makes Each and Sampled one kind in the formal layer": "yes, plan it."

> [!@bukzor] a6eaef15 line 1686: "ah i'd term those "mealy machine" versus "tea
> machine""

> [!@bukzor] a6eaef15 line 1319: "is class-based subscriptions helping us more
> than it's causing pain? I suspect we might should use our own objects rather
> than types."

A program is given a message only while it holds the subscription that
gave it; nothing subscribes or unsubscribes.
