---
label: CHILD_ROUTING_DECLARATION
standing: open
why:
  - reply-routing.md
  - ../python-implementation.md
---

# Who writes the routing when a parent embeds children?

A parent that embeds a child program has to route the child's commands,
subscriptions and messages back to itself, at every level. The spec's F6
says mapping is "all" that embedding needs. Under any answer to
[reply routing][rr] the parent can write each route by hand; the
declared-routing spike studied what else is possible, by reading the
library effect-tea and porting its useful half over the first-order
`wrap`. The integrated cores then built it over constructor tags, in both
languages, under their real loops. The candidates differ in who writes the
routes and who owns the child's state:

- [Hand routes only][hand]: the parent writes the route for each child.
- [Declared children adapter][decl]: the parent names its children and
  the adapter writes every route. The child's state stays in the parent's
  model, visible.
- [Hidden child state][hidden]: effect-tea's whole model. The library
  writes the routes and also keeps each child's state where the parent
  cannot see it.

This is separate from reply routing, which is about what a route is. It
was built over the first-order `wrap` and over the constructor tag; it was
not tried over the Elm-style mapper.

| | Hand routes only | Declared children adapter | Hidden child state |
|---|---|---|---|
| Who writes a route | the parent | the adapter, from a declaration | the library |
| The parent sees child state | yes | yes, as `{own, children}` | no |
| Added to the core | nothing | nothing: a module of 145 lines in TypeScript and 120 in Python (non-blank, non-comment), public API only | a large part of the API |
| A misspelt route | nine levels deep in first-order; one line over a constructor tag | one line, in both languages | not built, so not measured |
| What was built or read | the three acceptance-program designs | a first-order port; then a combinator over constructor tags in TypeScript and Python, run under the real loops, tests and type checks | effect-tea read as text, not run |

The size of the third: about half of effect-tea's API is composition and
routing, by the spike's own hand classification ([size][size]); the first
port shows the routing half ports in 139 lines ([port][port]), and the
other half is the cost of hiding state.

One question rides on the front-runner and is not a decision of its own
until the user wants it one: the module's routes equal a hand-written
parent's only because the module drops `none` from its batches and unwraps
a batch of one, which the core's `batch` does not do ([over constructor
tags][tags]). Either the module keeps that step, as both modules do,
or the core's `batch` normalizes. The spike estimates about 3 lines in the
TypeScript core, and test literals get shorter everywhere; the cost,
argued and not measured, is a `batch` that no longer records exactly what
`update` wrote.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend the
> [declared children adapter][decl], as an optional module and not in the
> core. It takes the half of effect-tea worth taking, the library writing
> the routes, and removes first-order's worst error, at no cost to the core
> and without hiding child state from `update` (F11). It composes with every
> other front-runner in both languages, over constructor tags and under the
> real loops, and its errors are one line. It is not tried over the
> Elm-style mapper, and in Python two mistakes still type-check.

## Ruling

[rr]: reply-routing.md
[hand]: child-routing-declaration.kb/hand-routes-only.md
[decl]: child-routing-declaration.kb/declared-children-adapter.md
[hidden]: child-routing-declaration.kb/hidden-child-state.md
[size]: ../findings.kb/effect-tea-size-breakdown.md
[port]: ../findings.kb/declared-children-port.md
[tags]: ../findings.kb/declared-children-over-constructor-tags.md
