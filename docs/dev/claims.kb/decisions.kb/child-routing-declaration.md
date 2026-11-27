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
library effect-tea and porting its useful half. The candidates differ in
who writes the routes and who owns the child's state:

- [Hand routes only][hand]: the parent writes the route for each child.
- [Declared children adapter][decl]: the parent names its children and
  the adapter writes every route. The child's state stays in the parent's
  model, visible.
- [Hidden child state][hidden]: effect-tea's whole model. The library
  writes the routes and also keeps each child's state where the parent
  cannot see it.

This is separate from reply routing, which is about what a route is. It
was built over the first-order `wrap` only; it was not tried over the
constructor tag or the Elm-style mapper.

| | Hand routes only | Declared children adapter | Hidden child state |
|---|---|---|---|
| Who writes a route | the parent | the adapter, from a declaration | the library |
| The parent sees child state | yes | yes, as `{own, children}` | no |
| Added to the core | nothing | nothing: about 140 lines over `wrap`, public API only | a large part of the API |
| A misspelt route, in first-order | nine levels deep | one line | not built, so not measured |
| What was built or read | the three acceptance-program designs | a port, 3 tests and type checks; not run under the real loop | effect-tea read as text, not run |

The size of the third: about half of effect-tea's API is composition and
routing, by the spike's own hand classification ([size][size]); the port
shows the routing half ports in 139 lines ([port][port]), and the
other half is the cost of hiding state.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend the
> [declared children adapter][decl], as an optional module and not in the
> core. It takes the half of effect-tea worth taking, the library writing
> the routes, and removes first-order's worst error, at no cost to the core
> and without hiding child state from `update` (F11). It is not tested
> under the real loop or over the other two route kinds.

## Ruling

[rr]: reply-routing.md
[hand]: child-routing-declaration.kb/hand-routes-only.md
[decl]: child-routing-declaration.kb/declared-children-adapter.md
[hidden]: child-routing-declaration.kb/hidden-child-state.md
[size]: ../findings.kb/effect-tea-size-breakdown.md
[port]: ../findings.kb/declared-children-port.md
